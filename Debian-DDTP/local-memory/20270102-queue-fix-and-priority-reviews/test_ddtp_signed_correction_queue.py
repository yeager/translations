import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_signed_correction_queue import current_attempt, timeout_status, review_ready


class CorrectionAttemptTests(unittest.TestCase):
    def test_new_drafts_require_verified_evidence_even_if_flags_pass(self):
        row = dict(signed_previous_sha256='previous', language_checked=True, review_note='draft')
        batch = Path('DDTP-signed-qa-fixes-600.json')
        with patch('ddtp_submit_signed_corrections.signed_previous', side_effect=ValueError('held')):
            self.assertFalse(review_ready(row, batch))
        with patch('ddtp_submit_signed_corrections.signed_previous', return_value={'package': 'example'}):
            self.assertTrue(review_ready(dict(row, language_checked=False), batch))

    def test_legacy_requires_local_review_flags(self):
        batch = Path('DDTP-signed-qa-fixes-598.json')
        self.assertFalse(review_ready(dict(signed_previous_sha256='previous'), batch))

    def test_old_package_write_does_not_block_new_preflight(self):
        history = [dict(package='thunar', status='attempt_started', timestamp=10)]
        self.assertEqual(timeout_status('thunar', 20, history), 'preflight_deferred')

    def test_new_attempt_requires_reconciliation(self):
        history = [dict(package='thunar', status='attempt_started', timestamp=21,
                        candidate_sha256='new')]
        self.assertTrue(current_attempt('thunar', 20, history, 'new'))
        self.assertFalse(current_attempt('thunar', 20, history, 'old'))
        self.assertEqual(timeout_status('thunar', 20, history), 'needs_check')
