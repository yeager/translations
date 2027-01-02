import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ddtp_intake_exact_signed_reuse import eligible_rows
from ddtp_queue_correct_worker import sha, candidate_sha


class SignedReuseIntakeTest(unittest.TestCase):
    def test_requires_exact_review_and_clean_qa(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch, qa, report = (root / n for n in ('batch.json', 'qa.json', 'review.json'))
            row = dict(package='example', description_md5='abc', popcon_rank=1,
                       original_short='A library', original_long=' A useful library.',
                       candidate_short='Ett bibliotek', candidate_long=' Ett användbart bibliotek.')
            row['source_sha256'] = sha(row['original_short'], row['original_long'])
            batch.write_text(json.dumps([row]))
            digest = hashlib.sha256(batch.read_bytes()).hexdigest()
            check = dict(package='example', source_sha256=row['source_sha256'],
                         candidate_sha256=candidate_sha(row), all_five_reports_current=True,
                         lint_errors=[], lint_warnings=[])
            qa.write_text(json.dumps(dict(batch_sha256=digest, rows=[check])))
            finding = dict(check, status='no_material_issue_identified', signed_provenance_verified=True)
            report.write_text(json.dumps(dict(batch_sha256=digest, rows=[finding])))
            self.assertEqual(len(list(eligible_rows(batch, qa, [report]))), 1)
            finding['status'] = 'scope_hold'
            report.write_text(json.dumps(dict(batch_sha256=digest, rows=[finding])))
            self.assertEqual(list(eligible_rows(batch, qa, [report])), [])
            batch.write_text(batch.read_text()+' ')
            with self.assertRaises(ValueError):
                list(eligible_rows(batch, qa, [report]))


if __name__ == '__main__':
    unittest.main()
