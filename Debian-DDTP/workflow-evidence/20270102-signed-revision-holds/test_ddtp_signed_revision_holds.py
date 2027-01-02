import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_signed_semantic_worker as worker
from ddtp_queue_correct_worker import sha, candidate_sha


class SignedRevisionHoldTest(unittest.TestCase):
    def test_only_exact_candidate_is_held(self):
        row = dict(package='example', release_sha256='a'*64,
                   original_short='example library', original_long=' A simple library.',
                   candidate_short='exempelbibliotek', candidate_long=' Ett enkelt bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        qa = dict(package=row['package'], all_five_reports_current=True, lint_errors=[],
                  source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row))
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            batch = folder/'DDTP-signed-qa-inventory-001.json'
            batch.write_text(json.dumps([row]))
            (folder/'DDTP-signed-qa-inventory-001-alla-granskningar.json').write_text(json.dumps(
                dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(), rows=[qa])))
            key = ('example', row['source_sha256'], candidate_sha(row))
            with patch.object(worker, 'blocked_revisions', return_value={key}):
                self.assertEqual(worker.eligible(folder, 'a'*64, {}, {}, 10000), [])
            with patch.object(worker, 'blocked_revisions', return_value={key[:2]+('other',)}):
                self.assertEqual(len(worker.eligible(folder, 'a'*64, {}, {}, 10000)), 1)


if __name__ == '__main__':
    unittest.main()
