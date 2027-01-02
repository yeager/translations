import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_archive_signed_correction_evidence as archive


class SignedCorrectionArchiveTest(unittest.TestCase):
    def test_only_exact_verified_saves(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = root / 'DDTP-signed-qa-fixes-037.json'
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång')
            row['source_sha256'] = archive.sha('Short', 'Long')
            batch.write_text(json.dumps([row]))
            batch.with_name(batch.stem + '-semantic.json').write_text('{}')
            check = dict(package='example', source_sha256=row['source_sha256'],
                         candidate_sha256=archive.candidate_sha(row),
                         all_five_reports_current=True, lint_errors=0)
            batch.with_name(batch.stem + '-alla-granskningar.json').write_text(json.dumps(
                dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(), rows=[check])))
            receipt = dict(package='example', source_sha256=row['source_sha256'],
                           candidate_sha256=archive.candidate_sha(row), account='yeager')
            log = root / 'DDTP-signed-force-submissions.jsonl'
            with patch.object(archive, 'verify_signed_present_comparison'):
                log.write_text(json.dumps(dict(receipt, status='fetched')) + '\n')
                self.assertEqual(list(archive.signed_snapshots(root)), [])
                log.write_text(''.join(json.dumps(dict(receipt, status=s)) + '\n'
                    for s in ('attempt_started', 'fetched', 'saved_verified')))
                snapshots = list(archive.signed_snapshots(root))
                self.assertEqual(len(snapshots), 1)
                self.assertEqual(len(snapshots[0][2]), 3)


if __name__ == '__main__':
    unittest.main()
