import tempfile
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
