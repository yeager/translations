import unittest
from unittest.mock import patch
from ddtp_model_account_review import comparison_groups,compare_group

def job(account,name):
    return (1,(account,name,'source','candidate'),dict(original_short='Short',
        original_long='First\n .\nSecond',candidate_short='Kort',candidate_long='Första\n .\nAndra'))

class ModelGroupTests(unittest.TestCase):
    def test_expanded_group_is_bounded_and_account_specific(self):
        jobs = [job('axel', str(i)) for i in range(6)] + [job('alma', 'other')]
        groups = comparison_groups(jobs, max_rows=5, max_chars=6000)
        self.assertEqual(list(map(len, groups)), [5, 1, 1])

    def test_segment_limit_prevents_oversized_responses(self):
        jobs = [job('axel', str(i)) for i in range(6)]
        for _, _, row in jobs:
            row['original_long'] += '\n .\nThird'
            row['candidate_long'] += '\n .\nTredje'
        groups = comparison_groups(jobs, max_rows=5, max_chars=6000)
        self.assertEqual(list(map(len, groups)), [3, 3])

    def test_grouping_keeps_accounts_and_limits(self):
        groups=comparison_groups([job('axel','a'),job('axel','b'),job('axel','c'),
                                  job('axel','d'),job('alma','e')])
        self.assertEqual(list(map(len,groups)),[3,1,1])
    def test_segment_results_map_to_exact_revision(self):
        def fake(pairs,account,labels=None):
            self.assertEqual(labels,['a']*3+['b']*3)
            return [dict(index=i,verdict='equivalent',reason=str(i)) for i in range(len(pairs))]
        jobs=[job('axel','a'),job('axel','b')]
        with patch('ddtp_model_account_review.compare_segments',side_effect=fake):
            out=compare_group(jobs)
        self.assertEqual([x['index'] for x in out[jobs[1][1]]],[0,1,2])
        self.assertEqual([x['reason'] for x in out[jobs[1][1]]],['3','4','5'])
    def test_mixed_accounts_rejected(self):
        with self.assertRaises(ValueError):compare_group([job('axel','a'),job('alma','b')])
