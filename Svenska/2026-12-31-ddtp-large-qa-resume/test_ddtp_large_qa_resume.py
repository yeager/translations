import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_alla_granskningar as qa


class LargeQaResumeTests(unittest.TestCase):
    def test_resumed_tools_are_not_limited_to_fifteen_minutes(self):
        with tempfile.TemporaryDirectory() as directory:
            batch = Path(directory) / "batch.json"
            raw = b"[]"
            batch.write_bytes(raw)
            batch.with_name("batch-l10n-lint.json").write_text(json.dumps({
                "batch_sha256": hashlib.sha256(raw).hexdigest(),
                "issues": [], "errors": 0, "warnings": 0, "linter_revision": "test",
            }))
            with patch.object(qa, "covers", return_value=False), patch.object(qa, "run") as run:
                qa.review(batch, reuse=True)
            self.assertEqual(len(run.call_args_list), 3)
            self.assertTrue(all(call.kwargs["timeout"] is None for call in run.call_args_list))

    def test_normal_review_retains_timeout(self):
        with patch.object(qa.subprocess, "run") as run:
            run.return_value.returncode = 0
            qa.run("tool")
        self.assertEqual(run.call_args.kwargs["timeout"], 900)


if __name__ == "__main__":
    unittest.main()
