import unittest
from ddtp_follow_archive_chain_098 import has
from ddtp_queue_correct_worker import candidate_sha

class ChainTests(unittest.TestCase):
 def setUp(self):
  self.row=dict(package='example',description_id=12,source_sha256='source',
                candidate_short='Exempel',candidate_long=' Text')
  self.record=dict(package='example',description_id=12,source_sha256='source',
                   candidate_sha256=candidate_sha(self.row),account='yeager',status='saved_verified')
 def test_saved_requires_exact_revision(self):
  self.assertTrue(has([self.record],self.row,'yeager','saved_verified'))
  for key in ('package','description_id','source_sha256','candidate_sha256','status'):
   with self.subTest(key=key):
    self.assertFalse(has([dict(self.record,**{key:'different'})],self.row,'yeager','saved_verified'))
 def test_review_requires_expected_owner(self):
  r=dict(self.record,account='malin',status='reviewed',owner='yeager')
  self.assertTrue(has([r],self.row,'malin','reviewed'))
  self.assertFalse(has([dict(r,owner='other')],self.row,'malin','reviewed'))
  self.assertFalse(has([r],self.row,'axel','reviewed'))
if __name__=='__main__':unittest.main()
