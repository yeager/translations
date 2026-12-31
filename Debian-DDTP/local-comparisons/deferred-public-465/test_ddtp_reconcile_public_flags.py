import time
import unittest
from ddtp_reconcile_public_flags import select,sha,candidate_sha

class SelectionTests(unittest.TestCase):
 def setUp(self):
  self.r=dict(package='example',original_short='A library',original_long='A useful library.',
              candidate_short='Ett bibliotek',candidate_long='Ett användbart bibliotek.')
  self.key=dict(package='example',source_sha256=sha('A library','A useful library.'),
                candidate_sha256=candidate_sha(self.r))
  self.flags=[dict(self.key,stage='publication_check')]
  self.records={'example':dict(description_id=12)}
  self.items={'example':self.r}
 def jobs(self,checks):
  return select(self.flags,checks,self.records,self.items,100000)
 def test_exact_revision_only(self):
  self.assertEqual(len(self.jobs([])),1)
  self.r['candidate_long']='Changed'
  self.assertEqual(self.jobs([]),[])
 def test_public_and_recent_failures_not_rechecked(self):
  self.assertEqual(self.jobs([dict(self.key,status='exact_public',checked_at=1)]),[])
  self.assertEqual(self.jobs([dict(self.key,status='public_not_exact',checked_at=99999)]),[])
  self.assertEqual(len(self.jobs([dict(self.key,status='public_not_exact',checked_at=1)])),1)
 def test_no_description_id(self):
  self.records.clear()
  self.assertEqual(self.jobs([]),[])
if __name__=='__main__':unittest.main()
