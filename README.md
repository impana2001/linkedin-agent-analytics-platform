# LinkedIn Agent Analytics Platform

End-to-end analytics platform for automated LinkedIn outreach data, built for the Polluxa Data Analyst Assessment.

## Scope
- Secure, idempotent and incremental ingestion
- Star-schema analytics model
- Automated data-quality checks and DQ history
- Statistical anomaly/risk scoring and capacity recommendations
- Power BI-ready KPI and risk metrics
- Dockerized application with CI/CD and structured logging

## Assessment note
Part 1 requires evidence from the candidate's own Polluxa/LinkedIn workspace. No credentials, session cookies, MFA approvals, or fabricated screenshots are stored in this repository. The `docs/part1_evidence/` folder is reserved for the candidate's dated evidence pack.

## Architecture
Source/API -> Ingestion -> Staging -> Star Schema -> DQ -> Risk Model -> Power BI

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m src.pipeline
```

The development pipeline uses synthetic sample data so it is reproducible without external credentials.

## Repository layout
- `src/` ingestion, transformation, quality and analytics logic
- `database/` schema and migration SQL
- `data/` synthetic development data
- `docs/` architecture, data dictionary and assessment evidence notes
- `powerbi/` DAX measure definitions and dashboard documentation
- `tests/` automated tests
- `.github/workflows/` CI pipeline
- `Dockerfile` / `docker-compose.yml` container setup
