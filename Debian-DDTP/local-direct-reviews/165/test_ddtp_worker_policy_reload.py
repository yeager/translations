import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_archive_submit_worker as worker


class PolicyRevisionTests(unittest.TestCase):
    def test_revision_tracks_policy_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            policy = path / 'policy.py'
            policy.write_text('a')
            with patch.object(worker, 'ROOT', path), patch.object(worker, 'POLICY_FILES', ('policy.py',)):
                before = worker.runtime_revision()
                self.assertEqual(before, worker.runtime_revision())
                policy.write_text('updated policy')
                self.assertNotEqual(before, worker.runtime_revision())
