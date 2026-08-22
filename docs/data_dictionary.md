# Data Dictionary

| Table | Column | Type | Business definition |
|---|---|---|---|
| dim_account | account_key | integer | Surrogate account key |
| dim_account | source_account_id | text | Source-system account identifier |
| dim_account | account_age_tier | text | Account age tier declared during agent setup |
| dim_account | daily_invite_limit | integer | Tier ceiling for daily invites |
| dim_account | daily_message_limit | integer | Tier ceiling for daily messages |
| dim_campaign | campaign_key | integer | Surrogate campaign key |
| dim_campaign | campaign_name | text | Outreach campaign name |
| dim_lead | lead_key | integer | Surrogate lead key |
| dim_lead | industry | text | Lead industry |
| dim_lead | seniority | text | Lead seniority |
| dim_lead | geography | text | Lead geography |
| fact_outreach | outreach_key | integer | Surrogate event key |
| fact_outreach | source_event_id | text | Idempotency key from source event |
| fact_outreach | event_ts | timestamp | Event occurrence timestamp |
| fact_outreach | event_type | text | Invite or message |
| fact_outreach | outcome | text | Accepted, declined, ghosted or replied |
| fact_outreach | response_time_hours | decimal | Hours to response when available |
| fact_outreach | cost | decimal | Estimated outreach cost |
| fact_outreach | revenue | decimal | Revenue attributed to event |
| pipeline_run_metadata | run_id | text | Unique pipeline execution identifier |
| pipeline_run_metadata | watermark_before/after | timestamp | Incremental-load boundaries |
| dq_results_history | composite_score | decimal | Weighted overall data-quality score |
