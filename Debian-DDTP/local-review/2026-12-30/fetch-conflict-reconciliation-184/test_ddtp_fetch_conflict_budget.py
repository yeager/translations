import unittest
from ddtp_fetch_conflict_budget import refusal_count

class BudgetTests(unittest.TestCase):
    def test_exact_revision_and_duplicate_recovery(self):
        row=dict(package='p',status='needs_check_existing',reason='fetch_conflict',
                 source_sha256='s',candidate_sha256='c',timestamp=10)
        history=[row,row,dict(row,timestamp=20),dict(row,candidate_sha256='other',timestamp=30),
                 dict(row,status='saved_verified',timestamp=40)]
        self.assertEqual(refusal_count(history,'p','s','c'),2)
        self.assertEqual(refusal_count(history,'p','other','c'),0)

if __name__=='__main__': unittest.main()
