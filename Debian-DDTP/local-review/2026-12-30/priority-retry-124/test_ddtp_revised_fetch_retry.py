import unittest
from ddtp_fetch_retry_gate import revised_retry_allowed, COOLDOWN
from ddtp_queue_correct_worker import candidate_sha

class RevisedRetryTest(unittest.TestCase):
 def setUp(self):
  self.row=dict(package='example',description_id=12,source_sha256='source',
                candidate_short='Ny',candidate_long=' Ny text')
  self.old=dict(status='needs_check_existing',reason='fetch_conflict',timestamp=100,
                description_id=12,source_sha256='source',candidate_sha256='old')
  self.manifest=dict(kind='fetch_conflict_revised_candidate',description_id=12,
                     source_sha256='source',old_candidate_sha256='old',
                     new_candidate_sha256=candidate_sha(self.row),note='Source comparison')
 def test_valid(self):
  self.assertTrue(revised_retry_allowed(self.row,self.old,100+COOLDOWN,self.manifest))
 def test_cooldown(self):
  self.assertFalse(revised_retry_allowed(self.row,self.old,99+COOLDOWN,self.manifest))
 def test_reject_uncertain_or_changed(self):
  for key,value in [('status','attempt_started'),('reason','timeout'),('description_id',13),
                    ('source_sha256','other'),('candidate_sha256','other')]:
   self.assertFalse(revised_retry_allowed(self.row,dict(self.old,**{key:value}),100+COOLDOWN,self.manifest))
  self.assertFalse(revised_retry_allowed(self.row,self.old,100+COOLDOWN,{}))
 def test_new_post_never_replayed(self):
  self.assertFalse(revised_retry_allowed(self.row,dict(self.old,status='saved_verified'),
                                         100+COOLDOWN,self.manifest))
if __name__=='__main__':unittest.main()
