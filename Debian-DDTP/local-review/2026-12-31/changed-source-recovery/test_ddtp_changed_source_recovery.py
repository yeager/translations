import unittest
from unittest.mock import patch
import ddtp_changed_source_recovery as recovery
from ddtp_queue_correct_worker import sha, candidate_sha


class ChangedSourceRecoveryTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(package='example', original_short='New source', original_long=' New text.',
                        candidate_short='Ny källa', candidate_long=' Ny text.',
                        description_id=2, live_source_checked=True)
        self.row['source_sha256'] = sha(self.row['original_short'], self.row['original_long'])
        self.prior = dict(status='saved_verified', source_sha256='old-source',
                          candidate_sha256='old-candidate', description_id=1)

    def test_exact_verified_save_only(self):
        with patch.object(recovery, 'latest_receipt', return_value=self.prior):
            proof = recovery.replacement_for(self.row, {})
            self.assertEqual(proof['new_candidate_sha256'], candidate_sha(self.row))
            self.assertIsNone(recovery.replacement_for(self.row, {'example': {'source_sha256': 'other'}}))
        for prior in (dict(self.prior, status='attempt_started'),
                      dict(self.prior, description_id=2),
                      dict(self.prior, source_sha256=self.row['source_sha256'])):
            with patch.object(recovery, 'latest_receipt', return_value=prior):
                self.assertIsNone(recovery.replacement_for(self.row, {}))

    def test_live_check_is_required(self):
        with patch.object(recovery, 'latest_receipt', return_value=self.prior):
            self.assertIsNone(recovery.replacement_for(dict(self.row, live_source_checked=False), {}))


if __name__ == '__main__':
    unittest.main()
