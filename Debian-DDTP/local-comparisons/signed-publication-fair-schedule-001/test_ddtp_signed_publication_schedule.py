import unittest
from ddtp_check_signed_live_publication import due_receipts


class PublicationScheduleTests(unittest.TestCase):
    def setUp(self):
        self.rows = {(n, 'source', 'candidate'): {'description_id': i}
                     for i, n in enumerate(('a', 'b', 'c', 'd'), 1)}
        self.ids = [(*key, value['description_id']) for key, value in self.rows.items()]

    def names(self, verified, latest, now=200000):
        return [key[0] for key, _ in due_receipts(self.rows, verified, latest, now)]

    def test_new_revisions_precede_old_due_checks(self):
        latest = {self.ids[0]: {'status': 'not_public_exact', 'timestamp': 100},
                  self.ids[1]: {'status': 'not_public_exact', 'timestamp': 200}}
        self.assertEqual(self.names(set(), latest), ['c', 'd', 'a', 'b'])

    def test_verified_and_recent_checks_are_skipped(self):
        latest = {self.ids[1]: {'status': 'not_public_exact', 'timestamp': 199000},
                  self.ids[2]: {'status': 'check_error', 'timestamp': 198000}}
        self.assertEqual(self.names({self.ids[0]}, latest), ['d', 'c'])

    def test_changed_candidate_or_id_does_not_inherit_check(self):
        other = ('a', 'source', 'older-candidate', 1)
        self.assertEqual(self.names({other}, {other: {'timestamp': 200000}})[0], 'a')


if __name__ == '__main__':
    unittest.main()
