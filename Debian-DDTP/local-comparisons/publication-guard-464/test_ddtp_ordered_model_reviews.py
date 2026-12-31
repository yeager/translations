import unittest
from ddtp_write_gate import documented_model_comparison_valid
from ddtp_verified_completion import chain_for

class OrderedModelReviewTest(unittest.TestCase):
 def test_model_requires_every_segment_and_no_later_hold(self):
  item=dict(original_short='one',original_long='two\n .\nthree',
            candidate_short='ett',candidate_long='två\n .\ntre')
  proof=dict(method='local_model_source_comparison',account_session='malin',
             model='qwen3-local',status='passed',timestamp=10,
             segments=[dict(index=i,verdict='equivalent',reason='matched') for i in range(3)])
  self.assertTrue(documented_model_comparison_valid([proof],'malin',item))
  self.assertFalse(documented_model_comparison_valid([proof,dict(status='needs_check',timestamp=11)],'malin',item))
  self.assertFalse(documented_model_comparison_valid([dict(proof,segments=proof['segments'][:2])],'malin',item))
  self.assertFalse(documented_model_comparison_valid([proof],'axel',item))
 def test_comparison_must_follow_previous_account(self):
  key=('pkg','src','dst')
  base=dict(package='pkg',source_sha256='src',candidate_sha256='dst',owner='yeager',
            review_method='assistant_separate_source_review',note='checked')
  rows=[dict(base,account='malin',status='reviewed',timestamp=10,review_count_before=0,review_count_after=1),
        dict(base,account='axel',status='reviewed',timestamp=20,review_count_before=1,review_count_after=2),
        dict(base,account='alma',status='published',timestamp=30,review_count_before=2,description_id=42)]
  passes={(a,*key):dict(compared_at=t,note='checked',method='assistant_separate_source_comparison')
          for a,t in [('axel',12),('alma',22)]}
  self.assertIsNotNone(chain_for(key,rows,40,passes,require_human_attestation=False))
  passes[('alma',*key)]['compared_at']=15
  self.assertIsNone(chain_for(key,rows,40,passes,require_human_attestation=False))
  self.assertIsNone(chain_for(key,rows,40,passes))
if __name__=='__main__':unittest.main()
