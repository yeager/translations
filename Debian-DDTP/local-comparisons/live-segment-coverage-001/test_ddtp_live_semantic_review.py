import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from ddtp_live_semantic_review import candidates, eligible, groups, compare_batch, complete_equivalent, VERSION
from unittest.mock import patch
from ddtp_queue_correct_worker import sha, candidate_sha

def example():
    row=dict(package='example',original_short='image library',
             original_long=' A library for reading images.',candidate_short='bildbibliotek',
             candidate_long=' Ett bibliotek för att läsa bilder.',popcon_rank=10)
    report=dict(package='example',source_sha256=sha(row['original_short'],row['original_long']),
                candidate_sha256=candidate_sha(row),all_five_reports_current=True,lint_errors=[])
    return row,report

class LiveSemanticTests(unittest.TestCase):
    def test_equivalence_requires_complete_nonempty_evidence(self):
        row,_=example()
        self.assertFalse(complete_equivalent(row,[]))
        self.assertFalse(complete_equivalent(row,[dict(index=0,verdict='equivalent',reason='')]))
        self.assertFalse(complete_equivalent(row,[dict(index=1,verdict='equivalent',reason='image library / bildbibliotek')]))
        self.assertFalse(complete_equivalent(row,[dict(index=0,verdict='equivalent',reason='image library / bildbibliotek')]))
        self.assertTrue(complete_equivalent(row,[dict(index=0,verdict='equivalent',reason='image library / bildbibliotek'),
            dict(index=1,verdict='equivalent',reason='reading images / läsa bilder')]))
    def test_groups_bound_segments_and_preserve_package_results(self):
        row,report=example()
        jobs=[(str(i),100,dict(row,package='pkg'+str(i)),report) for i in range(6)]
        self.assertEqual([len(g) for g in groups(jobs)],[5,1])
        def grouped(requests):
            return {key:[dict(index=0,verdict='equivalent',reason=key[1])]
                    for _,key,_ in requests}
        with patch('ddtp_live_semantic_review.compare_group',side_effect=grouped):
            result=compare_batch(jobs[:2],'malin')
        self.assertEqual(result['pkg1'][0]['reason'],'pkg1')

    def test_invalid_group_response_falls_back_to_individual(self):
        row,report=example()
        with patch('ddtp_live_semantic_review.compare_group',side_effect=ValueError), \
             patch('ddtp_live_semantic_review.compare',return_value=['individual']):
            result=compare_batch([('rev',100,row,report)],'malin')
        self.assertEqual(result['example'],['individual'])

    def test_hash_and_tool_gates(self):
        row,report=example()
        self.assertTrue(eligible(row,report,'example'))
        self.assertFalse(eligible(dict(row,candidate_long=' Annan text.'),report,'example'))
        self.assertFalse(eligible(row,dict(report,lint_errors=['error']),'example'))
        self.assertFalse(eligible(row,dict(report,all_five_reports_current=False),'example'))

    def test_candidates_require_current_report_and_are_not_repeated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); folder=root/'.ddtp-live-review-qa';folder.mkdir()
            row,report=example()
            batch=folder/'batch.json';batch.write_text(json.dumps([row]))
            path=folder/'batch.report.json'
            path.write_text(json.dumps(dict(batch=batch.name,
                batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),rows=[report])))
            audit=sqlite3.connect(':memory:');results=sqlite3.connect(':memory:')
            audit.executescript('CREATE TABLE audit(package,revision,checked,data); CREATE TABLE qa(revision,report);')
            results.executescript('CREATE TABLE comparisons(version,revision); CREATE TABLE failures(revision,retry);')
            audit.execute('INSERT INTO audit VALUES (?,?,?,?)',('example','rev',100000,json.dumps(row)))
            audit.execute('INSERT INTO qa VALUES (?,?)',('rev',str(path)))
            self.assertEqual(len(list(candidates(audit,results,root,100001))),1)
            exclude={('example',sha(row['original_short'],row['original_long']),candidate_sha(row))}
            self.assertEqual(list(candidates(audit,results,root,100001,excluded=exclude)),[])
            results.execute('INSERT INTO comparisons VALUES (?,?)',(VERSION,'rev'))
            self.assertEqual(list(candidates(audit,results,root,100001)),[])
            results.execute('DELETE FROM comparisons')
            batch.write_text('[]')
            self.assertEqual(list(candidates(audit,results,root,100001)),[])
            audit.close();results.close()

if __name__=='__main__':unittest.main()
