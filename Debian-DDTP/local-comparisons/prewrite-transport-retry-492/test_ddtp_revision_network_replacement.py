import unittest
from ddtp_revision_selection import already_done
from ddtp_queue_correct_worker import candidate_sha

class NetworkReplacementTests(unittest.TestCase):
 def setUp(self):
  self.row=dict(package='example',source_sha256='source',candidate_short='Ny',candidate_long='Text')
  self.manifest={'example':dict(source_sha256='source',new_candidate_sha256=candidate_sha(self.row),note='Källjämförd')}
  self.previous=dict(status='package_needs_check',description_id=None,source_sha256='source',
                     candidate_sha256='older',reason='<urlopen error Temporary failure in name resolution>')
 def test_prewrite_network_failure(self):
  self.assertFalse(already_done(self.row,{'example':self.previous},self.manifest))
 def test_attempt_or_changed_source_stays_held(self):
  for change in [dict(status='attempt_started'),dict(description_id=123),dict(source_sha256='other'),
                 dict(reason='Source changed')]:
   self.assertTrue(already_done(self.row,{'example':dict(self.previous,**change)},self.manifest))
if __name__=='__main__':unittest.main()
