#!/usr/bin/env python3
"""Read-only L3 triage summary combining log error counts and SQLite health checks."""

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


def summarize_db(db_path: Path) -> tuple[list[tuple], list[tuple]]:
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
        return batches, tx_summary
    finally:
        conn.close()


def main() -> int:
    base_dir = Path(__file__).resolve().parent.parent
    log_file = Path(sys.argv[1]) if len(sys.argv) > 1 else base_dir / "logs" / "tx_batch_sample.log"
    db_file = base_dir / "sql" / "autotriage.db"

    log_counts = summarize_logs(log_file)
    batches, tx_summary = summarize_db(db_file)

    print("=== AutoTriageOps Read-Only Triage Summary ===")
    print(f"Log ({log_file.name}): WARN={log_counts['WARN']}, ERROR={log_counts['ERROR']}")

    print("\n-- Batches --")
    for batch_id, job_name, status, err in batches:
        print(f"  {batch_id} | {job_name} | status={status} | error={err or 'NONE'}")

    print("\n-- Transaction Counts --")
    for status, err, total in tx_summary:
        print(f"  status={status} | error={err} | count={total}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
