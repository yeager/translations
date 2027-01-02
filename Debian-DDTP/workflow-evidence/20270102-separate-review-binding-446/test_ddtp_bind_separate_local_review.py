import unittest
import json,tempfile
from pathlib import Path
from unittest.mock import patch
from ddtp_bind_separate_local_review import validate_binding,can_bind,verified_binding,review_fields,digest
from ddtp_queue_correct_worker import sha,candidate_sha

class BindingTests(unittest.TestCase):
    def setUp(self):
        self.row=dict(package='example',original_short='Source',original_long=' Source text.',
                      candidate_short='Källa',candidate_long=' Källtext.')
        self.report=dict(batch_sha256='batch',qa_sha256='qa',reviewer='separate-agent-malin-role',
                         signed_source_verified=True,rows=[dict(package='example',
                         source_sha256=sha('Source',' Source text.'),
                         candidate_sha256=candidate_sha(self.row),verdict='equivalent',note='Compared.')])
    def test_valid(self):
        self.assertIn('example',validate_binding(self.report,'batch','qa',[self.row]))
    def test_stale(self):
        for key in ('batch_sha256','qa_sha256','reviewer','signed_source_verified'):
            r=dict(self.report);r[key]=None
            with self.assertRaises(ValueError):validate_binding(r,'batch','qa',[self.row])
    def test_changed_candidate(self):
        r=dict(self.row,candidate_short='Ändrad')
        with self.assertRaises(ValueError):validate_binding(self.report,'batch','qa',[r])
    def test_incomplete(self):
        with self.assertRaises(ValueError):validate_binding(dict(self.report,rows=[]),'batch','qa',[self.row])
    def test_later_status_preserved(self):
        self.assertTrue(can_bind('qa_pending'))
        for s in ('model_pending','local_compared','staging','staged','needs_check'):
            self.assertFalse(can_bind(s))
    def test_comparison_notes_must_match(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            batch,qa,review,comparison=[root/n for n in ('batch.json','qa.json','review.json','comparison.json')]
            batch.write_text(json.dumps([self.row]));qa.write_text('{}')
            report=dict(self.report,batch_sha256=digest(batch),qa_sha256=digest(qa))
            review.write_text(json.dumps(report))
            comparison.write_text(json.dumps(dict(rows=[dict(package='example',note='Changed')])) )
            with patch('ddtp_bind_separate_local_review.eligible',return_value=[self.row]):
                with self.assertRaises(ValueError):
                    verified_binding(batch,qa,review,comparison)
                comparison.write_text(json.dumps(dict(rows=[dict(package='example',note='Compared.')])) )
                rows,findings=verified_binding(batch,qa,review,comparison)
                self.assertEqual(len(rows),1)
                fields=review_fields(review,findings['example'])
                self.assertEqual(fields['separate_local_review_sha256'],digest(review))
                self.assertEqual(fields['separate_local_review_note'],'Compared.')
if __name__=='__main__':unittest.main()
