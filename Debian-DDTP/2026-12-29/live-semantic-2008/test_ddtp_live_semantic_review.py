import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from ddtp_live_semantic_review import candidates, eligible, VERSION
from ddtp_queue_correct_worker import sha, candidate_sha

def example():
    row=dict(package='example',original_short='image library',
             original_long=' A library for reading images.',candidate_short='bildbibliotek',
             candidate_long=' Ett bibliotek för att läsa bilder.',popcon_rank=10)
    report=dict(package='example',source_sha256=sha(row['original_short'],row['original_long']),
                candidate_sha256=candidate_sha(row),all_five_reports_current=True,lint_errors=[])
    return row,report

class LiveSemanticTests(unittest.TestCase):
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
            results.execute('INSERT INTO comparisons VALUES (?,?)',(VERSION,'rev'))
            self.assertEqual(list(candidates(audit,results,root,100001)),[])
            results.execute('DELETE FROM comparisons')
            batch.write_text('[]')
            self.assertEqual(list(candidates(audit,results,root,100001)),[])
            audit.close();results.close()

if __name__=='__main__':unittest.main()
