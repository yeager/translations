import unittest
from unittest.mock import patch
from ddtp_workbench_semantic_stage import compare_draft_group, draft_groups


def job(name):
    return (dict(package=name, source_sha256='src'+name, original_short='Short',
                 original_long='First', candidate_short='Kort', candidate_long='Första'), 'origin')


class WorkbenchGroupTest(unittest.TestCase):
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

    def test_groups_are_bounded(self):
        self.assertEqual(list(map(len, draft_groups([job(str(i)) for i in range(7)]))), [3,3,1])


if __name__ == '__main__':
    unittest.main()
