import unittest
import json
import tempfile
from unittest.mock import patch
from pathlib import Path
from ddtp_observed_pending import observed_reviews
from ddtp_server_format import prose_reflow_equivalent
from ddtp_ordered_model_worker import previous_review_times, unavailable_attempts


class ObservedPendingTests(unittest.TestCase):
    def test_only_account_markers_become_receipts(self):
        row = dict(package='example', source_sha256='src', candidate_short='kort', candidate_long='text')
        markers = [dict(account='malin', reviewed_by_you=True, review_count=1, observed_at=10),
                   dict(account='axel', reviewed_by_you=False, review_count=1, observed_at=11)]
        with patch('ddtp_observed_pending.observations', return_value=[(row, markers)]):
            receipts = list(observed_reviews(Path('.')))
        self.assertEqual(len(receipts), 1)
        self.assertEqual(receipts[0]['account'], 'malin')
        self.assertNotIn('review_count_before', receipts[0])
        self.assertEqual(len(previous_review_times(receipts, 'axel')), 1)
        self.assertFalse(previous_review_times(receipts, 'alma'))

    def test_prose_reflow_preserves_paragraphs_and_words(self):
        row = dict(candidate_short='kort', candidate_long='  En lång\n  text.\n .\n  Nästa.')
        page = dict(short_trans='kort', long_trans=' En lång text.\n .\n Nästa.')
        self.assertTrue(prose_reflow_equivalent(row, page))
        page['long_trans'] = ' En lång text. Nästa.'
        self.assertFalse(prose_reflow_equivalent(row, page))
        page['long_trans'] = ' En lång text.\n .\n Annan.'
        self.assertFalse(prose_reflow_equivalent(row, page))
        row['candidate_long'] = '- En lista'
        page['long_trans'] = '- En lista'
        self.assertFalse(prose_reflow_equivalent(row, page))

    def test_never_retry_uncertain_post(self):
        row = dict(package='x', source_sha256='s', candidate_sha256='c', account='axel',
                   status='attempt_started', timestamp=1)
        rejected = dict(row, status='preflight_deferred', error='x: current DDTSS revision differs')
        self.assertTrue(unavailable_attempts([row, rejected], now=10))
        self.assertFalse(unavailable_attempts([rejected], now=10))

    def test_resolved_hold_allows_preflight_but_never_replays_post(self):
        key = dict(package='x', source_sha256='s', candidate_sha256='c')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'flags.jsonl'
            path.write_text(json.dumps(dict(key, stage='source_comparison_resolved', timestamp=20))+'\n')
            rejected = dict(key, account='alma', status='preflight_deferred',
                            error='Revision is held for review', timestamp=10)
            with patch('ddtp_package_flags.PATH', path):
                self.assertFalse(unavailable_attempts([rejected], now=30))
                started = dict(key, account='alma', status='attempt_started', timestamp=11)
                self.assertTrue(unavailable_attempts([started, rejected], now=30))


if __name__ == '__main__':
    unittest.main()
