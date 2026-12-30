import unittest
from ddtp_revision_selection import obsolete,already_done
from ddtp_queue_correct_worker import candidate_sha

class SourceReplacementTests(unittest.TestCase):
 def setUp(self):
  self.old=dict(package='p',source_sha256='old',candidate_short='gammal',candidate_long='text')
  self.new=dict(package='p',source_sha256='new',candidate_short='ny',candidate_long='text')
  self.man={'p':dict(old_batch='old.json',old_source_sha256='old',source_sha256='new',
   old_candidate_sha256=candidate_sha(self.old),new_candidate_sha256=candidate_sha(self.new),note='Ny källa')}
 def test_only_exact_old_is_obsolete(self):
  self.assertTrue(obsolete(self.old,'old.json',self.man))
  self.assertFalse(obsolete(self.new,'new.json',self.man))
 def test_only_unsubmitted_source_rejection_can_be_replaced(self):
  record=dict(status='source_needs_check',source_sha256='old',candidate_sha256=candidate_sha(self.old))
  self.assertFalse(already_done(self.new,{'p':record},self.man))
  for status in ('attempt_started','saved_verified','needs_check_existing'):
   self.assertTrue(already_done(self.new,{'p':dict(record,status=status)},self.man))
  self.assertTrue(already_done(dict(self.new,source_sha256='wrong'),{'p':record},self.man))
 def test_review_gate_replacement_requires_exact_prewrite_refusal(self):
  new=dict(self.new,source_sha256='old')
  manifest={'p':dict(self.man['p'],kind='review_gate_refusal',source_sha256='old',new_candidate_sha256=candidate_sha(new))}
  refused=dict(status='package_needs_check',description_id=None,reason='Review gate: p',
               source_sha256='old',candidate_sha256=candidate_sha(self.old))
  self.assertFalse(already_done(new,{'p':refused},manifest))
  for changes in (dict(status='attempt_started'),dict(description_id=123),dict(reason='unknown')):
   self.assertTrue(already_done(new,{'p':dict(refused,**changes)},manifest))
if __name__=='__main__':unittest.main()
