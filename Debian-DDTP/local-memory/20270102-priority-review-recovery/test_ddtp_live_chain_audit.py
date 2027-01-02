import unittest
from datetime import datetime, timezone
from ddtp_live_chain_audit import audit

class LiveChainTests(unittest.TestCase):
 def setUp(self):
  self.key=dict(package='example',source_sha256='s',candidate_sha256='c')
  self.saved=[dict(self.key,status='saved_verified',description_id=4,timestamp=10)]
  self.reviews=[]
  self.passes={}
  for i,a in enumerate(('malin','axel','alma')):
   self.reviews.append(dict(self.key,account=a,owner='yeager',
       status='published' if i==2 else 'reviewed',review_count_before=i,
       review_count_after=i+1,description_id=4 if i==2 else None,
       timestamp=20+i*10,review_method='self_attested_human',packet_sha256='packet',
       review_note='Compared source'))
   if i:
    self.passes[(a,'example','s','c')]=dict(method='assistant_separate_source_comparison',
       compared_at=11,note='Compared source')
  self.check=dict(self.key,description_id=4,status='verified',submitted=True,
       timestamp_utc=datetime.fromtimestamp(50,timezone.utc).isoformat())
 def test_public_readback_must_follow_chain(self):
  result=audit(self.saved,self.reviews,[self.check],self.passes,100)
  self.assertEqual(result['public_exact_after_chain'],1)
  self.check['timestamp_utc']=datetime.fromtimestamp(30,timezone.utc).isoformat()
  self.assertEqual(audit(self.saved,self.reviews,[self.check],self.passes,100)['awaiting_public_readback'],1)
 def test_assistant_review_chain_without_human_attestation(self):
  for row in self.reviews:
   row['review_method']='assistant_separate_source_review'
   row.pop('packet_sha256',None)
  self.passes[('axel','example','s','c')]['compared_at']=25
  self.passes[('alma','example','s','c')]['compared_at']=35
  result=audit(self.saved,self.reviews,[self.check],self.passes,100)
  self.assertEqual(result['public_exact_after_chain'],1)
 def test_missing_pass_or_wrong_description_rejected(self):
  self.reviews[1]['review_method']='assistant_additional_source_review'
  self.assertEqual(audit(self.saved,self.reviews,[self.check],self.passes,100)['ordered_review_chains'],0)
 def test_different_public_text_is_separate_from_exact_publication(self):
  different=dict(self.key,older_candidate_sha256='c',description_id=4,
      signed_candidate_sha256='signed',public_candidate_sha256='signed',
      read_only=True,status='public_matches_signed_text',checked_at=60)
  self.check['timestamp_utc']=datetime.fromtimestamp(30,timezone.utc).isoformat()
  result=audit(self.saved,self.reviews,[self.check],self.passes,100,[different])
  self.assertEqual((result['public_exact_after_chain'],result['public_different_after_chain'],
                    result['awaiting_public_readback']),(0,1,0))
  for field,value in [('checked_at',39),('description_id',5),('public_candidate_sha256','c')]:
   stale=dict(different,**{field:value})
   self.assertEqual(audit(self.saved,self.reviews,[self.check],self.passes,100,[stale])
                    ['awaiting_public_readback'],1)
if __name__=='__main__': unittest.main()
