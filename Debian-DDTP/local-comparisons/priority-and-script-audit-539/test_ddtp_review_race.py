import unittest
from unittest.mock import Mock, patch

from ddtp_ordered_model_worker import unavailable_attempts
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import review_one


class ReviewRaceTests(unittest.TestCase):
    def test_other_account_count_increase_is_not_our_review(self):
        row = dict(package='example', original_short='Example library',
                   original_long=' A library.', candidate_short='Exempelbibliotek',
                   candidate_long=' Ett bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        client = Mock()
        client.get_review_page.return_value = dict(
            owner='yeager', short_orig=row['original_short'],
            long_orig=row['original_long'], short_trans=row['candidate_short'],
            long_trans=row['candidate_long'])
        before = dict(package='example', reviewed_by_you=False, note='needs initial review')
        after = dict(package='example', reviewed_by_you=False, note='had 1 review')
        with patch('ddtp_queue_review_corrected.paced_submit_review'), \
             patch('ddtp_queue_review_corrected.queue_item', return_value=after):
            with self.assertRaisesRegex(RuntimeError, 'this account was not confirmed'):
                review_one(client, 'malin', row, row, queue_snapshot=before)

    def test_only_expired_preflight_can_retry(self):
        key = dict(package='example', source_sha256='s', candidate_sha256='c', account='alma')
        preflight = dict(key, status='preflight_deferred', timestamp=10)
        attempt = dict(key, status='attempt_started', timestamp=11)
        identity = ('example', 's', 'c', 'alma')
        self.assertIn(identity, unavailable_attempts([preflight], now=20, retry_seconds=30))
        self.assertNotIn(identity, unavailable_attempts([preflight], now=50, retry_seconds=30))
        self.assertIn(identity, unavailable_attempts([preflight, attempt], now=500, retry_seconds=30))
        self.assertIn(identity, unavailable_attempts([dict(key, status='needs_check', timestamp=1)],
                                                      now=500, retry_seconds=30))


if __name__ == '__main__':
    unittest.main()
