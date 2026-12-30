import unittest
from ddtp_audit_draft_coverage import classify

class DraftCoverageTests(unittest.TestCase):
    def test_stages_do_not_double_count(self):
        counts,missing=classify(set('abcde'),dict(staged=set('ab'),ready=set('bc'),draft=set('cd')))
        self.assertEqual(counts,dict(staged=2,ready=1,draft=1))
        self.assertEqual(missing,{'e'})

if __name__=='__main__':unittest.main()
