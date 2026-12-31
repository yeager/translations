import unittest
from ddtp_ordered_model_worker import phase_ready

class ReviewPhaseTests(unittest.TestCase):
 def test_local_comparison_can_run_before_prior_vote(self):
  self.assertTrue(phase_ready('compare',None,0,1))
  self.assertTrue(phase_ready('compare',None,0,2))

 def test_live_application_still_requires_ordered_review(self):
  self.assertFalse(phase_ready('apply',None,1,1))
  self.assertFalse(phase_ready('apply',123,0,1))
  self.assertTrue(phase_ready('apply',123,1,1))
  self.assertTrue(phase_ready('apply',123,2,2))
