import unittest
from ddtp_offline_review import structured_target
from ddtp_queue_correct_worker import sha

class StructuredIntakeTests(unittest.TestCase):
 def setUp(self):
  self.r=dict(original_short='Library',original_long=' Features:\n * First item\n * Second item',
              local_short='Bibliotek',structured_candidate_long=' Funktioner:\n * Första punkten\n * Andra punkten')
  self.r['source_sha256']=sha(self.r['original_short'],self.r['original_long'])
  self.r['structured_source_sha256']=self.r['source_sha256']
  self.r['structured_candidate_sha256']=sha(self.r['local_short'],self.r['structured_candidate_long'])
 def test_exact_structure(self):
  self.assertEqual(structured_target(self.r),self.r['structured_candidate_long'])
 def test_changed_source_or_target_rejected(self):
  self.r['original_long']+=' changed'
  self.assertIsNone(structured_target(self.r))
  self.setUp();self.r['structured_candidate_long']+=' changed'
  self.assertIsNone(structured_target(self.r))
 def test_flattened_list_rejected_even_with_matching_hash(self):
  self.r['structured_candidate_long']=' Funktioner: Första punkten och andra punkten'
  self.r['structured_candidate_sha256']=sha(self.r['local_short'],self.r['structured_candidate_long'])
  self.assertIsNone(structured_target(self.r))
if __name__=='__main__':unittest.main()
