#!/usr/bin/env python3
"""Read-only L3 triage summary combining log error counts, SQLite health, and known errors."""

import re
import sqlite3
import sys
from pathlib import Path


def summarize_logs(log_path: Path) -> dict[str, int]:
    counts = {"WARN": 0, "ERROR": 0}
    if not log_path.exists():
        return counts
    pattern = re.compile(r"\b(WARN|ERROR)\b")
    for line in log_path.read_text(encoding="utf-8").splitlines():
        match = pattern.search(line)
        if match:
            counts[match.group(1)] += 1
    return counts


def summarize_db(db_path: Path) -> tuple[list[tuple], list[tuple], list[tuple]]:
    if not db_path.exists():
        raise FileNotFoundError(f"SQLite database not found: {db_path}")
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        cursor = conn.cursor()
        batches = cursor.execute(
            "SELECT batch_id, job_name, status, error_code FROM batches ORDER BY batch_id;"
        ).fetchall()
        tx_summary = cursor.execute(
            """
            SELECT status, COALESCE(error_code, 'NONE'), COUNT(*)
            FROM transactions
            GROUP BY status, COALESCE(error_code, 'NONE')
            ORDER BY COUNT(*) DESC;
            """
        ).fetchall()
        known_errs = cursor.execute(
            "SELECT error_code, title, runbook_ref, workaround FROM known_errors ORDER BY error_code;"
        ).fetchall()
        return batches, tx_summary, known_errs
    finally:
        conn.close()


def format_markdown(
    log_name: str,
    log_counts: dict[str, int],
    batches: list[tuple],
    tx_summary: list[tuple],
    known_errs: list[tuple],
) -> str:
    lines = [
        "## Automated Triage Snapshot (Read-Only)",
        f"- **Log ({log_name}):** `WARN={log_counts['WARN']}`, `ERROR={log_counts['ERROR']}`",
        "",
        "### Batches",
    ]
    for batch_id, job_name, status, err in batches:
        lines.append(f"- `{batch_id}` ({job_name}): status=`{status}`, error=`{err or 'NONE'}`")
    lines.append("")
    lines.append("### Transactions")
    for status, err, total in tx_summary:
        lines.append(f"- status=`{status}`, error=`{err}`, count=`{total}`")
    lines.append("")
    lines.append("### Known Errors & Runbooks")
    for code, title, runbook_ref, workaround in known_errs:
        lines.append(f"- `{code}` ({title}) -> Runbook: `{runbook_ref}` | Guardrail: {workaround}")
    return "\n".join(lines)


def main() -> int:
    base_dir = Path(__file__).resolve().parent.parent
    args = sys.argv[1:]
    as_markdown = "--markdown" in args
    positional = [a for a in args if not a.startswith("--")]

    log_file = Path(positional[0]) if positional else base_dir / "logs" / "tx_batch_sample.log"
    db_file = base_dir / "sql" / "autotriage.db"

    log_counts = summarize_logs(log_file)
    batches, tx_summary, known_errs = summarize_db(db_file)

    if as_markdown:
        print(format_markdown(log_file.name, log_counts, batches, tx_summary, known_errs))
        return 0

    print("=== AutoTriageOps Read-Only Triage Summary ===")
    print(f"Log ({log_file.name}): WARN={log_counts['WARN']}, ERROR={log_counts['ERROR']}")

    print("\n-- Batches --")
    for batch_id, job_name, status, err in batches:
        print(f"  {batch_id} | {job_name} | status={status} | error={err or 'NONE'}")

    print("\n-- Transaction Counts --")
    for status, err, total in tx_summary:
        print(f"  status={status} | error={err} | count={total}")

    print("\n-- Known Errors & Runbooks --")
    for code, title, runbook_ref, workaround in known_errs:
        print(f"  {code}: {title} | runbook={runbook_ref} | {workaround}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
