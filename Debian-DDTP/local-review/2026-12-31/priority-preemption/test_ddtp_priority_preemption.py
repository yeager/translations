import unittest
from ddtp_submit_yeager_reviewed_archive import priority_window, priority_preempted


class PriorityPreemptionTest(unittest.TestCase):
    def test_new_higher_priority_batch_is_not_a_failure(self):
        rows = [dict(package='example-low', popcon_rank=200)]
        window = priority_window(rows, set(), 10, [100])
        self.assertEqual(window, [])
        self.assertTrue(priority_preempted(window, rows, set(), [100]))
        self.assertFalse(priority_preempted(window, rows, {'example-low'}, [100]))

    def test_available_window_is_not_preempted(self):
        rows = [dict(package='example-high', popcon_rank=50)]
        window = priority_window(rows, set(), 10, [100])
        self.assertFalse(priority_preempted(window, rows, set(), [100]))


if __name__ == '__main__':
    unittest.main()
