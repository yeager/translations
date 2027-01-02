import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_offline_review as review


class QaProvenanceTest(unittest.TestCase):
    def test_qa_keeps_prior_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = sqlite3.connect(":memory:")
            db.execute("CREATE TABLE jobs(package,source,candidate,status,evidence,item,rank,retry)")
            item = {"package": "example"}
            db.execute("INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)",
                       ("example", "source", "candidate", "qa_pending",
                        json.dumps({"separate_review_sha256": "proof"}),
                        json.dumps(item), 1, 0))

            def report(*args, **kwargs):
                batch = next(Path(tmp).glob("batch-*.json"))
                batch.with_name(batch.stem + "-alla-granskningar.json").write_text(
                    json.dumps({"batch_sha256": hashlib.sha256(batch.read_bytes()).hexdigest(),
                                "rows": [{"package": "example", "lint_warnings": []}]}))

            with patch.object(review, "SPOOL", Path(tmp)), \
                 patch.object(review, "records", return_value=[("example", "source", "candidate", item)]), \
                 patch.object(review, "qa_row_usable", return_value=True), \
                 patch.object(review.subprocess, "run", side_effect=report), \
                 patch("ddtp_send_parallel.validate"):
                self.assertEqual(review.qa(db, 1), 1)
            status, raw = db.execute("SELECT status,evidence FROM jobs").fetchone()
            evidence = json.loads(raw)
            self.assertEqual(status, "model_pending")
            self.assertEqual(evidence["separate_review_sha256"], "proof")
            self.assertEqual(evidence["qa_report_sha256"],
                             hashlib.sha256(Path(evidence["qa_report"]).read_bytes()).hexdigest())
            db.close()
