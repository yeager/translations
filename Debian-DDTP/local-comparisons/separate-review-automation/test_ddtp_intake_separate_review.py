import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha, sha


class SeparateReviewTest(unittest.TestCase):
    def test_rejects_stale_review_before_intake(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            batch = root / 'batch.json'
            qa = root / 'batch-alla-granskningar.json'
            review = root / 'review.json'
            row = dict(package='example', original_short='Library', original_long=' Text',
                       candidate_short='Bibliotek', candidate_long=' Text')
            batch.write_text(json.dumps([row]))
            qa.write_text('{}')
            digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
            review.write_text(json.dumps(dict(batch_sha256=digest(batch), qa_sha256='stale',
                signed_source_verified=True, reviewer='separate-agent-malin-role',
                rows=[dict(package='example', source_sha256=sha('Library', ' Text'),
                    candidate_sha256=candidate_sha(row), verdict='equivalent', note='Checked')])))
            result = subprocess.run([sys.executable, 'ddtp_intake_separate_review.py', batch, review],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Review does not match', result.stderr)
            self.assertFalse((root / 'batch-comparison.json').exists())


if __name__ == '__main__':
    unittest.main()
