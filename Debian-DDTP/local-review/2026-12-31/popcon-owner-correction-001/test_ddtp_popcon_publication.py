import json,tempfile,unittest
from pathlib import Path
from ddtp_human_review import digest
from ddtp_verify_signed_publications import saved_rows

class PopconPublicationTest(unittest.TestCase):
 def test_only_exact_verified_owner_save(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d)
   (root/'DDTP-archive-yeager-submissions.jsonl').touch()
   r=dict(package='example',original_short='Source',original_long='Text',
          candidate_short='Källa',candidate_long='Text',source_sha256=digest('Source','Text'))
   key=(r['package'],r['source_sha256'],digest('Källa','Text'))
   (root/'DDTP-popcon-owner-correction-001.json').write_text(json.dumps([r]))
   log=root/'DDTP-popcon-owner-correction-001-submissions.jsonl'
   event=dict(package='example',source_sha256=key[1],candidate_sha256=key[2],
              account='yeager',owner_after='yeager',status='attempt_started')
   log.write_text(json.dumps(event)+'\n')
   self.assertNotIn(key,saved_rows(root))
   event['status']='saved_verified'
   log.write_text(json.dumps(event)+'\n')
   self.assertIn(key,saved_rows(root))
   event['candidate_sha256']='different'
   log.write_text(json.dumps(event)+'\n')
   self.assertNotIn(key,saved_rows(root))

if __name__=='__main__':unittest.main()
