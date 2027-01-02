import unittest

from ddtp_live_queue_audit import pending_packages


class PendingPackagesTests(unittest.TestCase):
    def test_unseen_before_expired_with_popcon_order_within_groups(self):
        queue = ['popular-expired', 'popular-unseen', 'less-popular-expired',
                 'less-popular-unseen']
        checked = {'popular-expired': 1, 'less-popular-expired': 2}
        self.assertEqual(
            pending_packages(queue, checked, {}, 100_000),
            ['popular-unseen', 'less-popular-unseen',
             'popular-expired', 'less-popular-expired'])

    def test_fresh_and_retry_delayed_are_skipped(self):
        queue = ['retry-unseen', 'fresh', 'expired', 'retry-expired']
        checked = {'fresh': 99_999, 'expired': 1, 'retry-expired': 1}
        retry = {'retry-unseen': 100_001, 'retry-expired': 100_001}
        self.assertEqual(pending_packages(queue, checked, retry, 100_000),
                         ['expired'])


if __name__ == '__main__':
    unittest.main()
