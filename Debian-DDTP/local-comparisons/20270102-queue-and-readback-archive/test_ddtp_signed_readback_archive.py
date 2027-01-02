import unittest
from ddtp_publish_public_readbacks import normalize_signed_readback


class SignedReadbackArchiveTests(unittest.TestCase):
    def test_exact_receipt_preserves_release(self):
        row=dict(package='pkg',source_sha256='src',candidate_sha256='tr',
                 status='exact_public',release_sha256='release',description_id=42,
                 url='https://ddtp.debian.org/',checked_at=100)
        receipt=normalize_signed_readback(row)
        self.assertEqual(receipt['status'],'verified')
        self.assertEqual(receipt['release_sha256'],'release')
        self.assertTrue(receipt['submitted'])
        self.assertEqual(row['status'],'exact_public')

    def test_incomplete_or_unmatched_receipts_rejected(self):
        self.assertIsNone(normalize_signed_readback({'status':'public_not_exact'}))
        self.assertIsNone(normalize_signed_readback(dict(status='exact_public')))
