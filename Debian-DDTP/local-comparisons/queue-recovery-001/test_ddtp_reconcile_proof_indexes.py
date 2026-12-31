import unittest
from ddtp_reconcile_expired_leases import proof_indexes


class ProofIndexTests(unittest.TestCase):
    def test_only_exact_successes_are_indexed(self):
        base = dict(package='p', source_sha256='s', candidate_sha256='c')
        sent = dict(base, description_id=12, status='saved_verified')
        reviewed = dict(base, account='malin', status='reviewed')
        submissions, reviews = proof_indexes(
            [sent, dict(sent, status='attempt_started')],
            [reviewed, dict(reviewed, status='needs_check')])
        self.assertEqual(submissions[('p', 's', 'c', 12)], sent)
        self.assertNotIn(('p', 's', 'c', 13), submissions)
        self.assertEqual(reviews[('p', 's', 'c', 'malin')], reviewed)
        self.assertNotIn(('p', 's', 'c', 'axel'), reviews)
