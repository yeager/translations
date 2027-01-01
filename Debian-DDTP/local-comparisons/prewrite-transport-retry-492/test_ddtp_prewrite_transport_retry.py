import time,unittest
from ddtp_revision_selection import already_done
from ddtp_queue_correct_worker import candidate_sha

class PrewriteTransportRetry(unittest.TestCase):
 def setUp(self):
  self.row=dict(package='example',source_sha256='source',candidate_short='Text',candidate_long='Text')
  self.prev=dict(status='package_needs_check',description_id=None,source_sha256='source',
    candidate_sha256=candidate_sha(self.row),reason='<urlopen error [Errno 101] Network is unreachable>',
    timestamp=time.time()-1900)
 def test_retry_after_cooldown(self):
  self.assertFalse(already_done(self.row,{'example':self.prev},{}))
 def test_no_retry_for_uncertain_or_changed(self):
  for change in (dict(status='attempt_started'),dict(description_id=12),dict(source_sha256='other'),
                 dict(candidate_sha256='other'),dict(timestamp=time.time()),dict(reason='Source changed')):
   with self.subTest(change=change):
    self.assertTrue(already_done(self.row,{'example':dict(self.prev,**change)},{}))
if __name__=='__main__':unittest.main()
