import unittest
from unittest.mock import patch
from ddtp_offline_review import triage_accepted

class TriageExceptionTest(unittest.TestCase):
    def test_clean_revision(self):
        item={}
        with patch('ddtp_offline_review.triage', return_value={'issues':[]}):
            self.assertTrue(triage_accepted(item))
        self.assertNotIn('triage_exception',item)
    def test_only_documented_exact_revision(self):
        item={}
        exception={'note':'Exact revision reviewed'}
        with patch('ddtp_offline_review.triage', return_value={'issues':['flag']}), \
             patch('ddtp_offline_review.recorded_exception', return_value=exception), \
             patch('ddtp_offline_review.valid_review_exception', return_value=False):
            self.assertFalse(triage_accepted(item))
        with patch('ddtp_offline_review.triage', return_value={'issues':['flag']}), \
             patch('ddtp_offline_review.recorded_exception', return_value=exception), \
             patch('ddtp_offline_review.valid_review_exception', return_value=True):
            self.assertTrue(triage_accepted(item))
        self.assertEqual(item['triage_exception'],exception)

if __name__ == '__main__':
    unittest.main()
