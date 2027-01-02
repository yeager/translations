import unittest

from ddtp_signed_correction_queue import current_attempt, timeout_status


class CorrectionAttemptTests(unittest.TestCase):
    def test_old_package_write_does_not_block_new_preflight(self):
        history = [dict(package='thunar', status='attempt_started', timestamp=10)]
        self.assertEqual(timeout_status('thunar', 20, history), 'preflight_deferred')

    def test_new_attempt_requires_reconciliation(self):
        history = [dict(package='thunar', status='attempt_started', timestamp=21,
                        candidate_sha256='new')]
        self.assertTrue(current_attempt('thunar', 20, history, 'new'))
        self.assertFalse(current_attempt('thunar', 20, history, 'old'))
        self.assertEqual(timeout_status('thunar', 20, history), 'needs_check')
