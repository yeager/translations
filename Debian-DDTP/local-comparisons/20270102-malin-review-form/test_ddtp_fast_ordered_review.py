import unittest
from unittest.mock import Mock, patch

from ddtp_queue_correct_worker import dc
from ddtp_queue_review_corrected import check_live_order, live_order_matches, review_one
from ddtp_queue_correct_worker import sha


class FastOrderedTests(unittest.TestCase):
    def test_form_parser_handles_empty_named_and_unknown(self):
        prefix = ', reviewer are:<br>'
        suffix = '<br>\n Log:'
        self.assertEqual(dc.parse_reviewers(prefix + '\n' + suffix), [])
        html = '<b>malin</b> <a href="/messageto/malin">message</a> <b>axel</b>'
        self.assertEqual(dc.parse_reviewers(prefix + html + suffix), ['malin', 'axel'])
        self.assertIsNone(dc.parse_reviewers(prefix + html + '<b>axel</b>' + suffix))
        self.assertIsNone(dc.parse_reviewers(prefix + 'unknown' + suffix))
        self.assertIsNone(dc.parse_reviewers('incomplete form'))

    def test_exact_preceding_accounts_required(self):
        self.assertTrue(live_order_matches({'reviewers': ['malin']}, 'axel'))
        self.assertTrue(live_order_matches({'reviewers': ['axel', 'malin']}, 'alma'))
        self.assertFalse(live_order_matches({'reviewers': ['other']}, 'axel'))
        self.assertFalse(live_order_matches({'reviewers': ['malin', 'malin']}, 'alma'))

    def test_missing_form_metadata_falls_back_to_queue(self):
        with patch('ddtp_queue_review_corrected.queue_item',
                   return_value=dict(reviewed_by_you=True, note='had 1')):
            with self.assertRaises(ValueError):
                check_live_order(Mock(), {}, 'pkg', 'axel')
        with patch('ddtp_queue_review_corrected.queue_item',
                   return_value=dict(reviewed_by_you=False, note='had 1')):
            check_live_order(Mock(), {}, 'pkg', 'axel')

    def test_changed_reviewers_block_post(self):
        row = dict(package='example', original_short='Example library',
                   original_long='A library.', candidate_short='Exempelbibliotek',
                   candidate_long='Ett bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        page = dict(owner='yeager', short_orig=row['original_short'],
                    long_orig=row['original_long'], short_trans=row['candidate_short'],
                    long_trans=row['candidate_long'], reviewers=['other'])
        client = Mock()
        client.get_review_page.return_value = page
        queue = dict(package='example', reviewed_by_you=False, note='had 1')
        with patch('ddtp_write_gate.human_review_authorized', return_value=True), \
             patch('ddtp_queue_review_corrected.paced_submit_review') as submit:
            submit.side_effect = lambda *a, **kw: kw['before_write']()
            with self.assertRaisesRegex(ValueError, 'reviewer names changed'):
                review_one(client, 'axel', row, row, queue_snapshot=queue, fast_ordered=True)
            self.assertEqual(submit.call_count, 1)

    def test_malin_uses_exact_empty_and_named_forms(self):
        row = dict(package='example', original_short='Example library',
                   original_long='A library.', candidate_short='Exempelbibliotek',
                   candidate_long='Ett bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        page = dict(owner='yeager', short_orig=row['original_short'],
                    long_orig=row['original_long'], short_trans=row['candidate_short'],
                    long_trans=row['candidate_long'], reviewers=[])
        self.assertTrue(live_order_matches(page, 'malin'))
        self.assertFalse(live_order_matches(dict(page, reviewers=['axel']), 'malin'))
        client = Mock()
        client.get_review_page.side_effect = [page, page, dict(page, reviewers=['malin'])]
        queue = dict(package='example', reviewed_by_you=False, note='needs initial review')
        with patch('ddtp_write_gate.human_review_authorized', return_value=True), \
             patch('ddtp_queue_review_corrected.paced_submit_review',
                   side_effect=lambda *a, **kw: kw['before_write']()), \
             patch('ddtp_queue_review_corrected.queue_item') as full_queue:
            result = review_one(client, 'malin', row, row, queue_snapshot=queue,
                                fast_ordered=True)
        self.assertEqual(result['review_count_before'], 0)
        self.assertEqual(result['review_count_after'], 1)
        full_queue.assert_not_called()

    def test_axel_confirmation_uses_exact_form_without_full_queue(self):
        row = dict(package='example', original_short='Example library',
                   original_long='A library.', candidate_short='Exempelbibliotek',
                   candidate_long='Ett bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        page = dict(owner='yeager', short_orig=row['original_short'],
                    long_orig=row['original_long'], short_trans=row['candidate_short'],
                    long_trans=row['candidate_long'], reviewers=['malin'])
        client = Mock()
        client.get_review_page.side_effect = [page, page, dict(page, reviewers=['malin', 'axel'])]
        queue = dict(package='example', reviewed_by_you=False, note='had 1')
        with patch('ddtp_write_gate.human_review_authorized', return_value=True), \
             patch('ddtp_queue_review_corrected.paced_submit_review',
                   side_effect=lambda *a, **kw: kw['before_write']()), \
             patch('ddtp_queue_review_corrected.queue_item') as full_queue:
            result = review_one(client, 'axel', row, row, queue_snapshot=queue,
                                fast_ordered=True)
        self.assertEqual(result['status'], 'reviewed')
        self.assertEqual(result['review_count_after'], 2)
        full_queue.assert_not_called()


if __name__ == '__main__':
    unittest.main()
