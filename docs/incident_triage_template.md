# L3 Incident Triage & Escalation Note

- **Incident ID / Severity:** (e.g., INC-1042 / P1 or P2)
- **Service & Batch Impact:** (e.g., tx-service, batch B-501 EOD_SETTLEMENT, batch B-502 SLA check)
- **Earliest Error / Start Timestamp:**
- **Blast Radius & SLA Risk:** (Failed/retry counts, customer/settlement impact, minutes to SLA breach)
- **Safe Read-Only Checks Already Run:** (Logs filtered, `df -h`, `ps aux`, `SELECT` queries, recent deployments)
- **Current Hypothesis / Known Error Match:**
- **Proposed Action & Rollback Plan:** (Never apply changes without a rollback path)
- **Escalation Owner Needed:** (e.g., DBA, Platform/Infra, App Dev)
