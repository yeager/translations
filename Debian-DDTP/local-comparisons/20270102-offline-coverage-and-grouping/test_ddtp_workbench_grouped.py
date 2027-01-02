import unittest
from unittest.mock import patch
from ddtp_workbench_semantic_stage import compare_draft_group, draft_groups
from ddtp_queue_correct_worker import candidate_sha


def job(name):
    return (dict(package=name, source_sha256='src'+name, original_short='Short',
                 original_long='First', candidate_short='Kort', candidate_long='Första'), 'origin')


class WorkbenchGroupTest(unittest.TestCase):
    def test_same_package_revisions_keep_separate_verdicts(self):
        first, _ = job('same')
        second = dict(first, source_sha256='different-source', candidate_short='Annan')
        def fake(group):
            return {key: [dict(index=0, verdict=('incorrect' if key[2] == 'different-source'
                                                 else 'equivalent'), reason='checked')]
                    for _, key, _ in group}, {}
        with patch('ddtp_workbench_semantic_stage.compare_group_resilient', side_effect=fake):
            rows = compare_draft_group([(first, 'test'), (second, 'test')])
        self.assertEqual([r['status'] for r in rows], ['compared', 'needs_check'])
        self.assertNotEqual(candidate_sha(first), candidate_sha(second))
        self.assertEqual(rows[1]['first'][0]['verdict'], 'incorrect')

    def test_second_pass_only_for_first_pass_matches(self):
        calls = []
        def fake(group):
            account = group[0][1][0]
            calls.append((account, [key[1] for _,key,_ in group]))
            return {key:[dict(index=i, verdict=('incorrect' if key[1]=='bad' and account=='yeager'
                                                else 'equivalent'), reason='checked')
                         for i in range(2)] for _,key,_ in group}, {}
        with patch('ddtp_workbench_semantic_stage.compare_group_resilient', side_effect=fake):
            rows = compare_draft_group([job('good'), job('bad')])
        self.assertEqual([r['status'] for r in rows], ['compared', 'needs_check'])
        self.assertEqual(calls, [('yeager',['good','bad']), ('malin',['good'])])
        self.assertNotIn('second', rows[1])

    def test_comparison_batches_preserve_all_five_identities(self):
        calls = []
        def fake(group):
            calls.append([key for _,key,_ in group])
            return {key:[dict(index=i,verdict='equivalent',reason='checked')
                         for i in range(2)] for _,key,_ in group}, {}
        with patch('ddtp_workbench_semantic_stage.compare_group_resilient', side_effect=fake):
            rows = compare_draft_group([job(str(i)) for i in range(5)])
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(r['status'] == 'compared' for r in rows))
        self.assertEqual([len(c) for c in calls], [5, 5])

    def test_grouping_keeps_distinct_revisions_and_origins(self):
        first, _ = job('same')
        second = dict(first, source_sha256='different-source', candidate_short='Annan')
        groups = draft_groups([(first, 'first'), (second, 'second'), (first, 'third')])
        self.assertEqual([(r['source_sha256'], origin) for group in groups for r, origin in group],
                         [(first['source_sha256'], 'first'), ('different-source', 'second'),
                          (first['source_sha256'], 'third')])

    def test_groups_are_bounded(self):
        self.assertEqual(list(map(len, draft_groups([job(str(i)) for i in range(7)]))), [3,3,1])


if __name__ == '__main__':
    unittest.main()
