import unittest
from ddtp_follow_signed_review_chain import confirmed
from ddtp_queue_correct_worker import candidate_sha


class SignedReviewChainTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(package='example', source_sha256='source',
                        candidate_short='Exempel', candidate_long=' Beskrivning.')
        self.receipt = dict(package='example', source_sha256='source',
                            candidate_sha256=candidate_sha(self.row),
                            account='malin', status='reviewed')

    def test_exact_receipt(self):
        self.assertTrue(confirmed([self.receipt], self.row, 'malin', 'reviewed'))

    def test_rejects_other_revision_or_account(self):
        self.assertFalse(confirmed([dict(self.receipt, candidate_sha256='old')],
                                   self.row, 'malin', 'reviewed'))
        self.assertFalse(confirmed([self.receipt], self.row, 'axel', 'reviewed'))
        self.assertFalse(confirmed([dict(self.receipt, status='needs_check')],
                                   self.row, 'malin', 'reviewed'))


if __name__ == '__main__':
    unittest.main()
