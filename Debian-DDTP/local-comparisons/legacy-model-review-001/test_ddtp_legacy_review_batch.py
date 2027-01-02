import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_legacy_review_batch import bind, evidence_digest, source_provenance, verify_sources


class LegacyReviewTests(unittest.TestCase):
    def test_exact_signed_source_required(self):
        row=dict(package='example', description_md5='abc',
                 original_short='short', original_long=' long')
        with patch('ddtp_legacy_review_batch.verify_indexes'), patch(
            'ddtp_legacy_review_batch.descriptions',
            return_value=iter([('abc','example',['Description-en: short',' long'])])):
            verify_sources([row])
        with patch('ddtp_legacy_review_batch.verify_indexes'), patch(
            'ddtp_legacy_review_batch.descriptions', return_value=iter([])):
            with self.assertRaises(ValueError):
                verify_sources([row])

    def test_evidence_digest_binds_full_record(self):
        self.assertNotEqual(evidence_digest('{"note":"a"}'),
                            evidence_digest('{"note":"b"}'))

    def test_release_change_is_recorded_after_source_revalidation(self):
        result=source_provenance({'release_sha256':'a'*64},'b'*64)
        self.assertEqual(result['original_release_sha256'],'a'*64)
        self.assertEqual(result['verified_release_sha256'],'b'*64)
        with self.assertRaises(ValueError):
            source_provenance({'release_sha256':'missing'},'b'*64)

    def test_stale_batch_rejected_before_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch=Path(tmp)/'batch.json'
            batch.write_text('[]')
            batch.with_suffix('.manifest.json').write_text(json.dumps({'batch_sha256':'old'}))
            batch.with_name('batch-alla-granskningar.json').write_text('{}')
            review=Path(tmp)/'review.json'
            review.write_text('{}')
            with self.assertRaises(ValueError):
                bind(batch,review)
