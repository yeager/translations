import unittest
from ddtp_coverage_audit import complete_pass, source_matches
from ddtp_queue_correct_worker import sha

class CoverageAuditTests(unittest.TestCase):
    def test_complete_ordered_equivalence(self):
        good=[dict(index=0,verdict='equivalent'),dict(index=1,verdict='equivalent')]
        self.assertTrue(complete_pass(good,2))
        self.assertFalse(complete_pass(good[:1],2))
        self.assertFalse(complete_pass(good[::-1],2))
        self.assertFalse(complete_pass([good[0],dict(index=1,verdict='uncertain')],2))
        self.assertFalse(complete_pass(None,2))

    def test_source_identity(self):
        row=dict(original_short='library',original_long=' details')
        row['source_sha256']=sha(row['original_short'],row['original_long'])
        self.assertTrue(source_matches(row,('library',' details')))
        self.assertFalse(source_matches(row,('other library',' details')))
        row['original_long']=' changed'
        self.assertFalse(source_matches(row,('library',' changed')))

if __name__=='__main__': unittest.main()
