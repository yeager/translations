import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ddtp_intake_signed_reuse_v3 import eligible_rows
from ddtp_queue_correct_worker import sha, candidate_sha


class SignedReuseV3Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.batch, self.qa, self.report = (Path(self.tmp.name)/n for n in ('batch.json','qa.json','report.json'))
        self.row = dict(package='example', description_md5='abc', popcon_rank=1,
                        original_short='A library', original_long=' A useful library.',
                        candidate_short='Ett bibliotek', candidate_long=' Ett användbart bibliotek.')
        self.row.update(source_sha256=sha(self.row['original_short'],self.row['original_long']))
        self.row['candidate_sha256'] = candidate_sha(self.row)
        self.batch.write_text(json.dumps([self.row]))
        self.digest = hashlib.sha256(self.batch.read_bytes()).hexdigest()
        self.check = dict(package='example', source_sha256=self.row['source_sha256'],
                          candidate_sha256=self.row['candidate_sha256'], all_five_reports_current=True,
                          lint_errors=[], lint_warnings=[])
        self.q = dict(batch_sha256=self.digest, rows=[self.check])
        self.save_qa()
        self.finding = dict(self.check, finding='semantically_equivalent')
        self.r = dict(batch_sha256=self.digest, qa_sha256=hashlib.sha256(self.qa.read_bytes()).hexdigest(),
                      signed_source_verified=True, rows=[self.finding])
        self.save_report()

    def save_qa(self):
        self.qa.write_text(json.dumps(self.q))

    def save_report(self):
        self.report.write_text(json.dumps(self.r))

    def rows(self):
        return list(eligible_rows(self.batch, self.qa, self.report))

    def test_exact_review_is_advisory_only(self):
        rows = self.rows()
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]['advisory_only'])
        self.assertFalse(rows[0]['second_pass_checked'])
        self.assertFalse(rows[0]['live_source_checked'])

    def test_stale_batch_or_qa_rejected(self):
        self.qa.write_text(self.qa.read_text()+' ')
        with self.assertRaises(ValueError):
            self.rows()
        self.qa.write_text(self.qa.read_text().rstrip())
        self.batch.write_text(self.batch.read_text()+' ')
        with self.assertRaises(ValueError):
            self.rows()

    def test_unverified_source_and_flagged_finding_rejected(self):
        self.r['signed_source_verified'] = False
        self.save_report()
        with self.assertRaises(ValueError):
            self.rows()
        self.r['signed_source_verified'] = True
        self.finding['finding'] = 'needs_check'
        self.save_report()
        self.assertEqual(self.rows(), [])

    def test_warning_or_candidate_mismatch_rejected(self):
        self.check['lint_warnings'] = ['warning']
        self.save_qa()
        self.r['qa_sha256'] = hashlib.sha256(self.qa.read_bytes()).hexdigest()
        self.save_report()
        self.assertEqual(self.rows(), [])
        self.check['lint_warnings'] = []
        self.finding['candidate_sha256'] = 'wrong'
        self.save_qa()
        self.r['qa_sha256'] = hashlib.sha256(self.qa.read_bytes()).hexdigest()
        self.save_report()
        self.assertEqual(self.rows(), [])


if __name__ == '__main__':
    unittest.main()
