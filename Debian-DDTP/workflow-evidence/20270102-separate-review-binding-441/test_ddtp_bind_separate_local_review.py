import unittest
from ddtp_bind_separate_local_review import validate_binding,can_bind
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
if __name__=='__main__':unittest.main()
