import unittest
from ddtp_ordered_model_worker import previous_review_times

class PreviousReviewTimesTests(unittest.TestCase):
 def test_exact_revision_and_valid_advances_only(self):
  base=dict(package='example',source_sha256='s',candidate_sha256='c',
            account='malin',status='reviewed',owner='yeager',
            review_count_before=0,review_count_after=1,timestamp=10)
  rows=[base,dict(base,timestamp=20),dict(base,timestamp=30,owner='other'),
        dict(base,timestamp=40,review_count_after=2),
        dict(base,timestamp=50,candidate_sha256='different'),
        dict(base,timestamp=60,account='axel')]
  self.assertEqual(previous_review_times(rows,'axel'),
                   {('example','s','c'):20,('example','s','different'):50})
  self.assertEqual(previous_review_times(rows,'alma'),{})

if __name__=='__main__':unittest.main()
