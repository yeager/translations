import unittest
from ddtp_archive_separate_review import validate_findings
from ddtp_queue_correct_worker import sha, candidate_sha

class ArchiveGuardTests(unittest.TestCase):
    def setUp(self):
        row=dict(package='example', original_short='example', original_long=' source',
                 candidate_short='exempel', candidate_long=' källa')
        key=dict(package='example',source_sha256=sha(row['original_short'],row['original_long']),
                 candidate_sha256=candidate_sha(row))
        self.rows=[row]
        self.review=dict(reviewer='separate-agent-malin-role',
                         rows=[dict(key,verdict='equivalent',note='checked')])
        self.qa=dict(rows=[dict(key,all_five_reports_current=True,lint_errors=[],lint_warnings=[])])
        self.comparison=dict(rows=[dict(key,finding='semantically_equivalent',note='checked')])

    def test_bound_review(self):
        validate_findings(self.rows,self.review,self.qa,self.comparison)

    def test_rejected_review_cannot_archive_as_approved(self):
        self.review['rows'][0]['verdict']='needs_check'
        with self.assertRaises(ValueError):
            validate_findings(self.rows,self.review,self.qa,self.comparison)

    def test_missing_or_changed_qa_cannot_archive(self):
        self.qa['rows'][0]['candidate_sha256']='other'
        with self.assertRaises(ValueError):
            validate_findings(self.rows,self.review,self.qa,self.comparison)

if __name__=='__main__': unittest.main()
