#!/usr/bin/env python3
"""Generate a structured L3 incident draft from read-only triage data."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.triage_report import summarize_db, summarize_logs  # noqa: E402


def build_incident_draft(
    log_name: str,
    log_counts: dict[str, int],
    batches: list[tuple],
    tx_summary: list[tuple],
    known_errs: list[tuple],
) -> str:
    failed_or_running = [b for b in batches if b[2] != "SUCCEEDED"]
    known_map = {code: (title, runbook, workaround) for code, title, runbook, workaround in known_errs}

    lines = [
        "# L3 Incident Draft (Generated Read-Only)",
        "",
        "## 1. Observed Signals",
        f"- **Log ({log_name}):** `WARN={log_counts['WARN']}`, `ERROR={log_counts['ERROR']}`",
    ]
    for status, err, total in tx_summary:
        lines.append(f"- **Transactions:** status=`{status}`, error=`{err}`, count=`{total}`")

    lines.extend(["", "## 2. Batch & SLA Watchlist"])
    for batch_id, job_name, status, err in failed_or_running:
        lines.append(f"- `{batch_id}` ({job_name}): status=`{status}`, error=`{err or 'NONE (check elapsed time vs SLA)'}`")

    lines.extend(["", "## 3. Matched Runbooks & Guardrails"])
    matched_any = False
    for _, _, _, err in batches:
        if err and err in known_map:
            matched_any = True
            title, runbook, workaround = known_map[err]
            lines.append(f"- `{err}` ({title}): open `{runbook}` — {workaround}")
    if not matched_any:
        lines.append("- No exact known error match on batches; inspect logs, recent deployments, and DB state.")

    lines.extend([
        "",
        "## 4. Safety & Escalation Checklist (Mandatory Before Changes)",
        "- Confirm blast radius (affected batches, transactions, and customer/settlement SLA).",
        "- Verify recent deployments and confirm a clean rollback plan.",
        "- Escalate to DB/Platform/App owner if change or pool/config tuning is needed.",
    ])
    return "\n".join(lines)


def main() -> int:
    log_file = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT_DIR / "logs" / "tx_batch_sample.log"
    db_file = ROOT_DIR / "sql" / "autotriage.db"

    log_counts = summarize_logs(log_file)
    batches, tx_summary, known_errs = summarize_db(db_file)
    print(build_incident_draft(log_file.name, log_counts, batches, tx_summary, known_errs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
