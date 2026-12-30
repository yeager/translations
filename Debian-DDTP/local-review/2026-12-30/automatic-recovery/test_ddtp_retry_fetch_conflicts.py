import unittest
from ddtp_retry_fetch_conflicts import eligible_retry
from ddtp_fetch_retry_gate import COOLDOWN
from ddtp_queue_correct_worker import candidate_sha

class RetrySelectionTests(unittest.TestCase):
 def setUp(self):
  self.row=dict(package='example',description_id=12,source_sha256='src',
                candidate_short='Ny',candidate_long=' Ny text')
  self.previous=dict(status='needs_check_existing',reason='fetch_conflict',
                     timestamp=100,description_id=12,source_sha256='src',
                     candidate_sha256=candidate_sha(self.row))
 def test_exact_revision(self):
  self.assertTrue(eligible_retry(self.row,'new.json',self.previous,{},100+COOLDOWN))
 def test_old_batch_not_selected(self):
  old=dict(self.row,candidate_short='Gammal')
  self.assertFalse(eligible_retry(old,'old.json',self.previous,{},100+COOLDOWN))
 def test_documented_replacement_and_obsolete(self):
  old=dict(self.row,candidate_short='Gammal')
  previous=dict(self.previous,candidate_sha256=candidate_sha(old))
  manifest={'example':dict(kind='fetch_conflict_revised_candidate',description_id=12,
    source_sha256='src',old_candidate_sha256=candidate_sha(old),
    new_candidate_sha256=candidate_sha(self.row),old_batch='old.json',note='Reviewed')}
  self.assertFalse(eligible_retry(old,'old.json',previous,manifest,100+COOLDOWN))
  self.assertTrue(eligible_retry(self.row,'new.json',previous,manifest,100+COOLDOWN))
 def test_uncertain_write_never_retried(self):
  self.assertFalse(eligible_retry(self.row,'new.json',dict(self.previous,status='attempt_started'),{},100+COOLDOWN))
if __name__=='__main__':unittest.main()
