import unittest
from unittest.mock import patch
from ddtp_signed_semantic_worker import reusable_evidence,MODEL

class ReuseTests(unittest.TestCase):
 def setUp(self):
  self.key=('new','pkg','source','target')
  self.old=dict(release_sha256='old',package='pkg',source_sha256='source',
    candidate_sha256='target',model=MODEL,status='equivalent',timestamp=123,
    segments=[dict(index=0,verdict='equivalent')])
 @patch('ddtp_model_account_review.segments',return_value=[('en','sv')])
 def test_exact(self,_):
  r=reusable_evidence(self.key,self.old,{})
  self.assertEqual(r['timestamp'],123)
  self.assertEqual(r['reused_from_release'],'old')
 @patch('ddtp_model_account_review.segments',return_value=[('en','sv')])
 def test_reject(self,_):
  for change in (dict(candidate_sha256='other'),dict(source_sha256='other'),dict(status='needs_check'),
                 dict(segments=[]),dict(model='other'),dict(release_sha256='new')):
   with self.subTest(change=change):
    self.assertIsNone(reusable_evidence(self.key,dict(self.old,**change),{}))
if __name__=='__main__':unittest.main()
