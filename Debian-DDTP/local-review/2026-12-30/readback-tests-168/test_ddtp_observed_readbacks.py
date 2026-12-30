import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ddtp_current_submitted_revisions import import_observed_readbacks
from ddtp_queue_correct_worker import sha,candidate_sha

class ObservedReadbackTest(unittest.TestCase):
 def test_public_readback_requires_prior_identity_and_qa(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); n='libaprutil1t64'
   old=dict(package=n,original_short='source',original_long='text',
            candidate_short='old',candidate_long='text')
   old['source_sha256']=sha('source','text')
   new=dict(old,candidate_short='ny',description_id=12,previous_sha256=candidate_sha(old))
   batch=root/'DDTP-aprutil-existing-public-readback-167.json'
   raw=json.dumps([new]).encode();batch.write_bytes(raw)
   q=dict(package=n,source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(new),
          all_five_reports_current=True,lint_errors=[])
   batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(
       dict(batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   receipt=dict(package=n,status='existing_public_readback',description_id=12,
                source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(new),
                previous_candidate_sha256=candidate_sha(old),timestamp=20,url='https://example.test')
   log=batch.with_suffix('.jsonl')
   records={n:dict(description_id=12,timestamp=10)};rows={n:old}
   log.write_text(json.dumps(dict(receipt,description_id=13))+'\n')
   import_observed_readbacks(root,records,rows,'aprutil')
   self.assertEqual(rows[n],old)
   log.write_text(json.dumps(receipt)+'\n')
   import_observed_readbacks(root,records,rows,'aprutil')
   self.assertEqual(rows[n],new)
   self.assertEqual(records[n]['status'],'public_verified')

if __name__=='__main__':unittest.main()
