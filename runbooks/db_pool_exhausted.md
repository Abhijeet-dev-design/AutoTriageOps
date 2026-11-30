# Runbook: DB_POOL_EXHAUSTED (tx-service & batch-job)

## 1. Safe Read-Only Checks First (No Restart Yet)
- Check earliest error timestamp and affected batch/transaction IDs in service logs.
- Check host disk space (`df -h`) and active processes (`ps aux`) to rule out disk full or stuck processes.
- Check database connection count and active/blocked sessions before changing pool settings.

## 2. Blast Radius & Rollback Awareness
- A connection pool error can impact both real-time transactions (`tx-service`) and scheduled jobs (`batch-job`).
- Any pool limit or configuration change must have a documented rollback value and owner approval.
