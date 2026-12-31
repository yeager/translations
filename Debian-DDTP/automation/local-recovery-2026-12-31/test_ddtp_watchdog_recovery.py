import unittest
import ddtp_watchdog as watchdog


class LocalRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.attempts = {}
        self.calls = []

    def recover(self, stem, state, now, enabled=True):
        return watchdog.recover_local_failure(
            stem, {'ActiveState': state}, self.attempts, now, enabled,
            lambda *args: self.calls.append(args))

    def test_only_failed_local_services(self):
        self.assertIsNone(self.recover('ddtp-archive-submit-worker', 'failed', 1000))
        self.assertIsNone(self.recover('ddtp-workbench-semantic', 'activating', 1000))
        self.assertIsNone(self.recover('ddtp-workbench-semantic', 'failed', 1000, False))
        self.assertEqual(self.calls, [])

    def test_backoff_and_hourly_limit(self):
        stem = 'ddtp-workbench-semantic'
        self.assertEqual(self.recover(stem, 'failed', 1000), 'queued')
        self.assertIsNone(self.recover(stem, 'failed', 1001))
        self.assertEqual(self.recover(stem, 'failed', 1900), 'queued')
        self.assertEqual(self.recover(stem, 'failed', 2800), 'queued')
        self.assertIsNone(self.recover(stem, 'failed', 3700))
        self.assertEqual(self.recover(stem, 'failed', 4600), 'queued')
        self.assertEqual(self.calls[0], ('systemctl', '--user', 'start', '--no-block', stem+'.service'))


if __name__ == '__main__':
    unittest.main()
