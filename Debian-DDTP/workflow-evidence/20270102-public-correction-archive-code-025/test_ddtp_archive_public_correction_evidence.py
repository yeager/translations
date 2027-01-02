import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_archive_public_correction_evidence as archive


class PublicCorrectionEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.batch = self.root / 'batch.json'
        self.review = self.root / 'batch-comparison.json'
        self.obs = self.root / 'observations.jsonl'
        self.receipt = self.root / 'batch-submission.jsonl'
        self.obs.write_text('public observation')
        row = dict(package='example', original_short='Short', original_long='Long',
                   candidate_short='Kort', candidate_long='Lång',
                   public_observation_sha256=self.digest(self.obs))
        row['source_sha256'] = archive.sha('Short', 'Long')
        self.batch.write_text(json.dumps([row]))
        self.qa = self.root / 'batch-alla-granskningar.json'
        self.qa.write_text(json.dumps(dict(batch_sha256=self.digest(self.batch),
                                           all_five_reports_current=1, lint_errors=0)))
        self.review.write_text(json.dumps(dict(input_sha256=self.digest(self.batch),
            observation_sha256=self.digest(self.obs), signed_source_verified=True,
            rows=[dict(package='example', source_sha256=row['source_sha256'],
                       candidate_sha256=archive.candidate_sha(row), finding='semantically_equivalent')])))
        self.receipt.write_text('receipt')
        self.patches = [patch.object(archive, 'artifacts', return_value=(
            self.batch, self.review, self.obs, self.receipt)),
            patch.object(archive, 'receipt_state', return_value='saved_verified')]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)

    @staticmethod
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def test_exact_evidence(self):
        files = archive.evidence_files({}, self.root)
        self.assertIn(self.batch, files)
        self.assertIn(self.receipt, files)
        self.assertIn(self.digest(self.batch), archive.manifest(files))

    def test_changed_observation_rejected(self):
        self.obs.write_text('changed')
        with self.assertRaises(ValueError):
            archive.evidence_files({}, self.root)

    def test_unverified_save_excluded(self):
        with patch.object(archive, 'receipt_state', return_value='uncertain'):
            self.assertEqual(archive.evidence_files({}, self.root), [])


if __name__ == '__main__':
    unittest.main()
