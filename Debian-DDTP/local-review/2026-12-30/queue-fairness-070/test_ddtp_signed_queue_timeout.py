import unittest
from ddtp_signed_correction_queue import timeout_status


class SignedQueueTimeoutTests(unittest.TestCase):
    def test_read_only_wait_is_retryable(self):
        history = [dict(package='pkg', status='attempt_started', timestamp=9)]
        self.assertEqual(timeout_status('pkg', 10, history), 'preflight_deferred')

    def test_started_write_requires_reconciliation(self):
        history = [dict(package='pkg', status='attempt_started', timestamp=11)]
        self.assertEqual(timeout_status('pkg', 10, history), 'needs_check')

    def test_other_package_does_not_block(self):
        history = [dict(package='other', status='attempt_started', timestamp=11)]
        self.assertEqual(timeout_status('pkg', 10, history), 'preflight_deferred')


if __name__ == '__main__':
    unittest.main()
