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
        self.assertEqual(self.names({}, latest), ['c', 'd', 'a', 'b'])

    def test_verified_and_recent_checks_are_skipped(self):
        latest = {self.ids[1]: {'status': 'not_public_exact', 'timestamp': 199000},
                  self.ids[2]: {'status': 'check_error', 'timestamp': 198000}}
        self.assertEqual(self.names({self.ids[0]: 100}, latest), ['d', 'c'])

    def test_changed_candidate_or_id_does_not_inherit_check(self):
        other = ('a', 'source', 'older-candidate', 1)
        self.assertEqual(self.names({other: 200000}, {other: {'timestamp': 200000}})[0], 'a')

    def test_review_triggers_fresh_check_after_earlier_public_match(self):
        key = self.ids[0][:3]
        old = {self.ids[0]: 199900}
        latest = {self.ids[0]: {'status': 'public_exact', 'timestamp': 199900}}
        result = due_receipts(self.rows, old, latest, 200000, {key: 199950})
        self.assertEqual(result[0][0], key)
        latest[self.ids[0]] = {'status': 'not_public_exact', 'timestamp': 199980}
        self.assertNotIn(key, [k for k, _ in due_receipts(self.rows, old, latest, 200000,
                                                         {key: 199950})])

    def test_review_before_save_does_not_trigger_recheck(self):
        key = self.ids[0][:3]
        self.rows[key]['timestamp'] = 199950
        latest = {self.ids[0]: {'status': 'not_public_exact', 'timestamp': 199980}}
        result = due_receipts(self.rows, {}, latest, 200000, {key: 199900})
        self.assertNotIn(key, [k for k, _ in result])


if __name__ == '__main__':
    unittest.main()
