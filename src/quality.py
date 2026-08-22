"""Automated data-quality checks and composite scoring."""
from __future__ import annotations
import pandas as pd

VALID_EVENT_TYPES = {"invite", "message"}
VALID_OUTCOMES = {"accepted", "declined", "ghosted", "replied"}
WEIGHTS = {"completeness": .25, "uniqueness": .20, "validity": .25, "timeliness": .15, "referential_integrity": .15}

def quality_report(df: pd.DataFrame, max_age_days: int = 30, pass_threshold: float = 90.0) -> dict:
    if df.empty:
        return {"composite_score": 0.0, "status": "FAIL"}
    required = ["event_id", "account_id", "campaign_id", "lead_id", "event_ts", "event_type", "outcome"]
    completeness = 100 * df[required].notna().all(axis=1).mean()
    uniqueness = 100 * df["event_id"].is_unique
    validity = 100 * (df["event_type"].isin(VALID_EVENT_TYPES) & df["outcome"].isin(VALID_OUTCOMES)).mean()
    age_days = (pd.Timestamp.now(tz="UTC") - pd.to_datetime(df["event_ts"], utc=True)).dt.total_seconds() / 86400
    timeliness = 100 * (age_days <= max_age_days).mean()
    refs = ["account_id", "campaign_id", "lead_id"]
    referential = 100 * df[refs].notna().all(axis=1).mean()
    scores = {"completeness": completeness, "uniqueness": uniqueness, "validity": validity, "timeliness": timeliness, "referential_integrity": referential}
    composite = sum(scores[k] * WEIGHTS[k] for k in scores)
    return {**scores, "composite_score": round(composite, 2), "status": "PASS" if composite >= pass_threshold else "FAIL"}
