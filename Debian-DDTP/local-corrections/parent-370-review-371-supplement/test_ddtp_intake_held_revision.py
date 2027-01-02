import unittest
from ddtp_intake_corrected_081 import can_replace_held


class HeldRevisionTests(unittest.TestCase):
    def test_same_candidate_cannot_be_retired_and_reinserted(self):
        for status in ('manual_required', 'needs_check'):
            self.assertFalse(can_replace_held([('same', status, None)], 'same', 'same'))

    def test_only_exact_held_predecessor_can_be_replaced(self):
        self.assertTrue(can_replace_held([('old', 'needs_check', None)], 'old', 'new'))
        self.assertFalse(can_replace_held([('old', 'staged', None)], 'old', 'new'))
        self.assertFalse(can_replace_held([('other', 'needs_check', None)], 'old', 'new'))


if __name__ == '__main__':
    unittest.main()
