import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_reconcile_signed_public as mod


class ReconcilePublicTests(unittest.TestCase):
    def test_only_exact_public_result_clears_queue(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue, audit = root / 'queue', root / 'audit'
            batch = 'DDTP-signed-qa-fixes-001.json'
            (root / batch).write_text(json.dumps([dict(package='example', source_sha256='src',
                candidate_short='kort', candidate_long='text')]))
            queue.write_text(json.dumps(dict(package='example', batch=batch, status='needs_check'))+'\n')
            with patch.multiple(mod, ROOT=root, QUEUE=queue, AUDIT=audit):
                with patch.object(mod.subprocess, 'run', return_value=subprocess.CompletedProcess(
                        [], 1, 'Already public example', 'error')):
                    mod.reconcile(1, 'example', batch)
                self.assertEqual(len(mod.lines(queue)), 1)
                with patch.object(mod.subprocess, 'run', return_value=subprocess.CompletedProcess(
                        [], 0, 'Already public example\n', '')):
                    mod.reconcile(1, 'example', batch)
                self.assertEqual(mod.lines(queue)[-1]['status'], 'public_equivalent')
                self.assertTrue(mod.lines(audit)[-1]['read_only'])


if __name__ == '__main__':
    unittest.main()
