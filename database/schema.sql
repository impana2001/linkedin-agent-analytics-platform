-- Star schema. Fact grain: one outreach event per lead-account timestamp.
CREATE TABLE IF NOT EXISTS dim_account (
 account_key INTEGER PRIMARY KEY,
 source_account_id TEXT NOT NULL UNIQUE,
 account_age_tier TEXT NOT NULL,
 risk_classification TEXT NOT NULL,
 daily_invite_limit INTEGER NOT NULL,
 daily_message_limit INTEGER NOT NULL,
 status TEXT NOT NULL,
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dim_campaign (
 campaign_key INTEGER PRIMARY KEY,
 source_campaign_id TEXT NOT NULL UNIQUE,
 campaign_name TEXT NOT NULL,
 target_segment TEXT,
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dim_lead (
 lead_key INTEGER PRIMARY KEY,
 source_lead_id TEXT NOT NULL UNIQUE,
 industry TEXT,
 seniority TEXT,
 geography TEXT,
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dim_date (
 date_key INTEGER PRIMARY KEY,
 full_date TEXT NOT NULL UNIQUE,
 year INTEGER NOT NULL,
 month INTEGER NOT NULL,
 day INTEGER NOT NULL,
 week INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS fact_outreach (
 outreach_key INTEGER PRIMARY KEY,
 source_event_id TEXT NOT NULL UNIQUE,
 account_key INTEGER NOT NULL,
 campaign_key INTEGER NOT NULL,
 lead_key INTEGER NOT NULL,
 date_key INTEGER NOT NULL,
 event_ts TEXT NOT NULL,
 event_type TEXT NOT NULL,
 outcome TEXT,
 response_time_hours REAL,
 cost REAL DEFAULT 0,
 revenue REAL DEFAULT 0,
 FOREIGN KEY(account_key) REFERENCES dim_account(account_key),
 FOREIGN KEY(campaign_key) REFERENCES dim_campaign(campaign_key),
 FOREIGN KEY(lead_key) REFERENCES dim_lead(lead_key),
 FOREIGN KEY(date_key) REFERENCES dim_date(date_key)
);
CREATE TABLE IF NOT EXISTS pipeline_run_metadata (
 run_id TEXT PRIMARY KEY,
 started_at TEXT NOT NULL,
 ended_at TEXT,
 rows_in INTEGER DEFAULT 0,
 rows_out INTEGER DEFAULT 0,
 status TEXT NOT NULL,
 watermark_before TEXT,
 watermark_after TEXT,
 error_message TEXT
);
CREATE TABLE IF NOT EXISTS dq_results_history (
 dq_run_id TEXT PRIMARY KEY,
 run_id TEXT NOT NULL,
 checked_at TEXT NOT NULL,
 completeness_score REAL NOT NULL,
 uniqueness_score REAL NOT NULL,
 validity_score REAL NOT NULL,
 timeliness_score REAL NOT NULL,
 referential_integrity_score REAL NOT NULL,
 composite_score REAL NOT NULL,
 status TEXT NOT NULL,
 FOREIGN KEY(run_id) REFERENCES pipeline_run_metadata(run_id)
);
CREATE INDEX IF NOT EXISTS idx_fact_event_ts ON fact_outreach(event_ts);
CREATE INDEX IF NOT EXISTS idx_fact_account_date ON fact_outreach(account_key, date_key);
