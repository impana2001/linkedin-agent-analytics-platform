import pandas as pd
from src.quality import quality_report
from src.risk_model import recommended_capacity

def test_quality_passes_clean_data():
    df = pd.DataFrame({
        "event_id": ["E1"], "account_id": ["A1"], "campaign_id": ["C1"], "lead_id": ["L1"],
        "event_ts": ["2026-08-21T10:00:00Z"], "event_type": ["invite"], "outcome": ["accepted"]
    })
    assert quality_report(df)["status"] == "PASS"

def test_capacity_respects_tier_limit():
    assert recommended_capacity(3.0, 30) == 15
