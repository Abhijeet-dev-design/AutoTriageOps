# AutoTriageOps

A hands-on L3 Production Support lab project combining Linux read-only diagnostics, SQLite health checks, ITIL incident/problem/change workflows, and Python triage/incident-draft automation.

## Project Structure
- `scripts/triage_health.sh` — Read-only disk, process, and log triage script.
- `sql/01_schema.sql`, `sql/02_seed.sql`, `sql/03_triage_queries.sql` — Relational schema, sample data, and read-only SQL checks (`batches`, `transactions`, `deployments`, `known_errors`).
- `runbooks/db_pool_exhausted.md` — Starter L3 runbook with safe checks and escalation guidance.
- `docs/incident_triage_template.md`, `docs/rca_and_known_error_template.md` — ITIL triage, escalation, RCA, and Known Error templates.
- `scripts/triage_report.py` — Read-only log + SQLite triage summary (`--markdown` supported).
- `scripts/incident_draft.py` — Generates a structured incident draft with matched runbooks and safety guardrails.
- `tests/test_triage_report.py` — Unit tests for log parsing and incident draft generation.

## Core L3 Safety Principles
- Start with **read-only** checks (`SELECT`, `?mode=ro`, log filters) before making changes.
- Assess **blast radius** and **SLA impact** early.
- Never apply changes without an approved path, **rollback plan**, and clear **escalation** ownership.
