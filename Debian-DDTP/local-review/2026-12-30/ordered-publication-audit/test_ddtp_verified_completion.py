import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ddtp_verified_completion import audit, chain_for, receipts


class VerifiedCompletionTest(unittest.TestCase):
    def setUp(self):
        self.key = ('example', 'source', 'candidate')
        self.base = dict(package='example', source_sha256='source', candidate_sha256='candidate',
                         owner='yeager', review_method='self_attested_human', packet_sha256='packet', note='Compared')
        self.rows = [
            dict(self.base, account='malin', status='reviewed', timestamp=10,
                 review_count_before=0, review_count_after=1),
            dict(self.base, account='axel', status='reviewed', timestamp=20,
                 review_count_before=1, review_count_after=2),
            dict(self.base, account='alma', status='published', timestamp=30,
                 review_count_before=2, description_id=42),
        ]
        self.passes = {(a, 'example', 'source', 'candidate'):
                       dict(compared_at=5, note='Separate source comparison')
                       for a in ('axel', 'alma')}

    def test_exact_ordered_chain_before_release(self):
        self.assertIsNotNone(chain_for(self.key, self.rows, 40, self.passes))
        self.assertIsNone(chain_for(self.key, self.rows, 25, self.passes))
        self.assertIsNone(chain_for(self.key, self.rows[:2], 40, self.passes))
        self.rows[1]['candidate_sha256'] = 'different'
        self.assertIsNone(chain_for(self.key, self.rows, 40, self.passes))

    def test_signed_membership_is_required(self):
        signed = [dict(self.base, status='signed_no_swedish')]
        self.assertEqual(audit(signed, self.rows, 40, self.passes)['signed_with_three_account_chain'], 0)
        signed[0]['status'] = 'signed_exact'
        self.assertEqual(audit(signed, self.rows, 40, self.passes)['signed_with_three_account_chain'], 1)

    def test_existing_receipts_do_not_advance(self):
        self.rows[0]['verified_existing_review'] = True
        self.assertIsNone(chain_for(self.key, self.rows, 40, self.passes))

    def test_model_pass_cannot_replace_human_attestation(self):
        self.rows[1]['review_method'] = 'local_model_source_comparison'
        self.assertIsNone(chain_for(self.key, self.rows, 40, self.passes))
        self.rows[1]['review_method'] = 'self_attested_human'
        del self.rows[1]['packet_sha256']
        self.assertIsNone(chain_for(self.key, self.rows, 40, self.passes))

    def test_assistant_comparison_is_not_human_review(self):
        signed = [dict(self.base, status='signed_exact', description_md5=['abc'])]
        self.rows[1]['review_method'] = 'assistant_additional_source_review'
        self.passes[('axel', 'example', 'source', 'candidate')]['compared_at'] = 35
        result = audit(signed, self.rows, 40, self.passes)
        self.assertEqual(result['signed_with_three_account_chain'], 0)
        self.assertEqual(result['postpublication_checked_unique_descriptions'], 0)

    def test_unique_description_count_deduplicates(self):
        signed = [dict(self.base, status='signed_exact', description_md5=['abc', 'abc'])]
        result = audit(signed, self.rows, 40, self.passes)
        self.assertEqual(result['signed_with_three_account_unique_descriptions'], 1)

    def test_ordered_automated_chain_counts_without_human_signoff(self):
        signed = [dict(self.base, status='signed_exact', description_md5=['abc', 'abc'])]
        for row in self.rows:
            row['review_method'] = 'assistant_separate_source_review'
        self.passes[('axel', *self.key)]['compared_at'] = 15
        self.passes[('alma', *self.key)]['compared_at'] = 25
        result = audit(signed, self.rows, 40, self.passes)
        self.assertEqual(result['signed_with_ordered_unique_descriptions'], 1)
        self.assertEqual(result['signed_with_three_account_unique_descriptions'], 1)
        self.assertEqual(result['signed_with_human_attested_chain'], 0)
        self.assertEqual(result['signed_exact_missing_chain'], 0)

    def test_unordered_automated_checks_are_not_complete(self):
        signed = [dict(self.base, status='signed_exact', description_md5=['abc'])]
        for row in self.rows:
            row['review_method'] = 'assistant_separate_source_review'
        self.passes[('axel', *self.key)]['compared_at'] = 35
        self.passes[('alma', *self.key)]['compared_at'] = 25
        result = audit(signed, self.rows, 40, self.passes)
        self.assertEqual(result['signed_with_three_account_chain'], 0)
        self.assertEqual(result['signed_exact_missing_chain'], 1)

    def test_separate_account_journals_are_included(self):
        self.rows[0]['review_method'] = 'assistant_separate_source_review'
        self.rows[1]['review_method'] = 'assistant_additional_source_review'
        self.rows[2]['review_method'] = 'assistant_additional_source_review'
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'DDTP-separate-malin-reviews.jsonl').write_text(json.dumps(self.rows[0])+'\n')
            (root/'DDTP-additional-reviews.jsonl').write_text(
                ''.join(json.dumps(row)+'\n' for row in self.rows[1:]))
            self.assertIsNone(chain_for(self.key, receipts(root), 40, self.passes))


if __name__ == '__main__':
    unittest.main()
