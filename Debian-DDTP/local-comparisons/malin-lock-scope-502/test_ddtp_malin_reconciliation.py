import unittest
from unittest.mock import patch,Mock
import ddtp_separate_malin_review as review

class ReconciliationTests(unittest.TestCase):
 def test_description_ids_are_bound_to_verified_revision(self):
  base=dict(package='example',source_sha256='source',candidate_sha256='target')
  rows=[dict(base,status='saved_verified',description_id=42),
        dict(base,status='attempt_started',description_id=43),
        dict(base,status='saved_verified',description_id=0)]
  self.assertEqual(review.saved_description_ids(rows),
                   {('example','source','target'):{42}})
 def setUp(self):
  self.item=dict(package='example',original_short='Short',original_long='Long',
                 candidate_short='Kort',candidate_long='Lång')
  self.client=Mock()
  self.client.get_review_page.return_value=dict(owner='yeager',short_orig='Short',long_orig='Long')
 def test_existing_review_requires_exact_text(self):
  with patch.object(review,'queue_item',return_value={'reviewed_by_you':True}), \
       patch.object(review,'live_candidate_matches',return_value=True):
   self.assertEqual(review.reconcile_started(self.client,self.item)['status'],'reviewed')
  self.client.submit_review.assert_not_called()
 def test_changed_text_never_replayed(self):
  with patch.object(review,'queue_item',return_value={'reviewed_by_you':True}), \
       patch.object(review,'live_candidate_matches',return_value=False):
   with self.assertRaises(ValueError):review.reconcile_started(self.client,self.item)
  self.client.submit_review.assert_not_called()
 def test_public_match_is_not_claimed_as_review(self):
  with patch.object(review,'queue_item',return_value=None), \
       patch.object(review,'public_exact',return_value=123):
   self.assertEqual(review.reconcile_started(self.client,self.item)['status'],'already_public')
 def test_missing_public_is_unresolved(self):
  with patch.object(review,'queue_item',return_value=None), \
       patch.object(review,'public_exact',return_value=None):
   with self.assertRaises(ValueError):review.reconcile_started(self.client,self.item)

if __name__=='__main__':unittest.main()
