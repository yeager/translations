import json
import tempfile
import unittest
from pathlib import Path
from ddtp_review_priority import correction_keys

class SignedPriorityTest(unittest.TestCase):
 def test_only_latest_verified_owner_receipt(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder)
   base=dict(package='example',source_sha256='src',candidate_sha256='new',
             account='yeager',description_id=12)
   path=root/'DDTP-signed-force-submissions.jsonl'
   path.write_text('\n'.join(json.dumps(dict(base,status=s)) for s in
                             ('attempt_started','fetched','saved_verified'))+'\n')
   self.assertIn(('example','src','new'),correction_keys(root))
   with path.open('a') as f:f.write(json.dumps(dict(base,status='needs_check'))+'\n')
   self.assertNotIn(('example','src','new'),correction_keys(root))
 def test_unverified_owner_excluded(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder)
   (root/'DDTP-signed-force-submissions.jsonl').write_text(json.dumps(
       dict(package='example',source_sha256='src',candidate_sha256='new',
            account='other',description_id=12,status='saved_verified'))+'\n')
   self.assertFalse(correction_keys(root))
if __name__=='__main__':unittest.main()
