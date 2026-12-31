import unittest
from ddtp_malin_model_worker import attempted_revisions

class RetryTests(unittest.TestCase):
 def test_prepost_failure_retried_after_cooldown(self):
  row=dict(package='p',source_sha256='s',candidate_sha256='c',status='needs_check',timestamp=100)
  self.assertIn(('p','s','c'),attempted_revisions([row],now=200))
  self.assertNotIn(('p','s','c'),attempted_revisions([row],now=4000))
 def test_uncertain_post_never_repeated(self):
  rows=[dict(package='p',source_sha256='s',candidate_sha256='c',status=s,timestamp=100)
        for s in ('attempt_started','needs_check')]
  self.assertIn(('p','s','c'),attempted_revisions(rows,now=4000))
