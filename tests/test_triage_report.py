import tempfile
import unittest
from pathlib import Path

from scripts.incident_draft import build_incident_draft
from scripts.triage_report import summarize_logs


class TestTriageReport(unittest.TestCase):
    def test_summarize_logs_counts_warn_and_error(self) -> None:
        sample = (
            "2026-11-30T08:00:01Z INFO tx-service ok\n"
            "2026-11-30T08:01:12Z WARN tx-service retry\n"
            "2026-11-30T08:02:00Z ERROR batch-job DB_POOL_EXHAUSTED\n"
            "2026-11-30T08:02:04Z ERROR tx-service DB_POOL_EXHAUSTED\n"
        )
        with tempfile.TemporaryDirectory() as tmp_dir:
            log_file = Path(tmp_dir) / "sample.log"
            log_file.write_text(sample, encoding="utf-8")
            counts = summarize_logs(log_file)
            self.assertEqual(counts, {"WARN": 1, "ERROR": 2})

    def test_build_incident_draft_includes_runbook_and_guardrails(self) -> None:
        draft = build_incident_draft(
            log_name="tx_batch_sample.log",
            log_counts={"WARN": 1, "ERROR": 2},
            batches=[("B-501", "EOD_SETTLEMENT", "FAILED", "DB_POOL_EXHAUSTED")],
            tx_summary=[("FAILED", "DB_POOL_EXHAUSTED", 2)],
            known_errs=[(
                "DB_POOL_EXHAUSTED",
                "Database connection pool exhausted",
                "runbooks/db_pool_exhausted.md",
                "Verify active sessions and rollback config first.",
            )],
        )
        self.assertIn("runbooks/db_pool_exhausted.md", draft)
        self.assertIn("rollback plan", draft.lower())


if __name__ == "__main__":
    unittest.main()
