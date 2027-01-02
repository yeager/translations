import unittest
from ddtp_intake_signed_memory_440 import decision

class GuardTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(decision([], 'old'), 'insert')
    def test_exact_model_pending(self):
        self.assertEqual(decision([('old','model_pending')], 'old'), 'replace')
    def test_other_revision(self):
        self.assertEqual(decision([('other','model_pending')], 'old'), 'skip')
    def test_active_stages_preserved(self):
        for status in ('qa_pending','assistant_compared','staged','needs_check'):
            self.assertEqual(decision([('old',status)], 'old'), 'skip')
    def test_multiple_active(self):
        self.assertEqual(decision([('old','model_pending'),('other','staged')], 'old'), 'skip')

if __name__=='__main__':
    unittest.main()
