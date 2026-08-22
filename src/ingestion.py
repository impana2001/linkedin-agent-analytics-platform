"""Incremental, idempotent ingestion for outreach events."""
from __future__ import annotations
import hashlib
import logging
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

LOGGER = logging.getLogger(__name__)

@dataclass
class RunMetadata:
    run_id: str
    started_at: str
    rows_in: int = 0
    rows_out: int = 0
    status: str = "RUNNING"
    watermark_before: str | None = None
    watermark_after: str | None = None
    error_message: str | None = None

def stable_id(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]

def load_incremental(path: str, watermark: str | None = None, retries: int = 3, backoff: int = 2) -> tuple[pd.DataFrame, RunMetadata]:
    run_id = stable_id(datetime.now(timezone.utc).isoformat())
    meta = RunMetadata(run_id, datetime.now(timezone.utc).isoformat(), watermark_before=watermark)
    for attempt in range(1, retries + 1):
        try:
            df = pd.read_csv(Path(path))
            meta.rows_in = len(df)
            df["event_ts"] = pd.to_datetime(df["event_ts"], utc=True)
            if watermark:
                cutoff = pd.Timestamp(watermark, tz="UTC")
                df = df[df["event_ts"] > cutoff]
            df = df.drop_duplicates(subset=["event_id"], keep="last").sort_values("event_ts")
            meta.rows_out = len(df)
            meta.watermark_after = df["event_ts"].max().isoformat() if not df.empty else watermark
            meta.status = "SUCCESS"
            return df, meta
        except Exception as exc:
            meta.error_message = str(exc)
            if attempt == retries:
                meta.status = "FAILED"
                raise
            sleep_for = backoff ** (attempt - 1)
            LOGGER.warning("ingestion_retry attempt=%s sleep=%s error=%s", attempt, sleep_for, exc)
            time.sleep(sleep_for)
    raise RuntimeError("unreachable")
