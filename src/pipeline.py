"""CLI entry point for the reproducible analytics pipeline."""
import json
import logging
from src.ingestion import load_incremental
from src.quality import quality_report
from src.risk_model import account_risk

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def main() -> None:
    df, run = load_incremental("data/sample_outreach_data.csv")
    dq = quality_report(df)
    risk = account_risk(df)
    logging.info("run_id=%s status=%s rows_in=%s rows_out=%s", run.run_id, run.status, run.rows_in, run.rows_out)
    print(json.dumps({"run": run.__dict__, "data_quality": dq, "risk": risk.to_dict(orient="records")}, indent=2, default=str))

if __name__ == "__main__":
    main()
