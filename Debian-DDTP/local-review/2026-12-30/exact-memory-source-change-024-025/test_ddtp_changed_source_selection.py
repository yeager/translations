import unittest
from ddtp_revision_selection import already_done
from ddtp_queue_correct_worker import candidate_sha

class ChangedSourceTest(unittest.TestCase):
 def test_only_exact_new_description_supersedes_verified_save(self):
  row=dict(package='pkg',source_sha256='new',description_id=2,candidate_short='Ny',candidate_long='Text')
  prior=dict(status='saved_verified',source_sha256='old',candidate_sha256='oldtext',description_id=1)
  entry=dict(kind='changed_source_new_description',old_source_sha256='old',
   old_candidate_sha256='oldtext',old_description_id=1,new_description_id=2,
   source_sha256='new',new_candidate_sha256=candidate_sha(row),note='Source changed')
  self.assertFalse(already_done(row,{'pkg':prior},{'pkg':entry}))
  for changed in (dict(entry,new_description_id=3),dict(entry,note=''),
                  dict(entry,old_source_sha256='different')):
   self.assertTrue(already_done(row,{'pkg':prior},{'pkg':changed}))
  self.assertTrue(already_done(row,{'pkg':dict(prior,status='attempt_started')},{'pkg':entry}))

if __name__=='__main__':unittest.main()
