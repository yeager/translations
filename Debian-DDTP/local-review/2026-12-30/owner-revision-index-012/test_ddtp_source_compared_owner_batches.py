import hashlib,json,tempfile,unittest
from pathlib import Path
from ddtp_current_submitted_revisions import import_source_compared_owner_batches
from ddtp_queue_correct_worker import sha,candidate_sha

class OwnerBatchImportTest(unittest.TestCase):
 def test_requires_matching_live_source_qa_and_receipt(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);stem='DDTP-ecore-owner-correction-007';name='example'
   old=dict(package=name,original_short='source',original_long='long',source_sha256=sha('source','long'),candidate_short='gammal',candidate_long='text')
   row=dict(old,candidate_short='ny',translation_sha256=candidate_sha(old))
   raw=json.dumps([row]).encode();(root/(stem+'.json')).write_bytes(raw)
   q=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),all_five_reports_current=True,lint_errors=[])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(dict(batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   pre=dict(package=name,owner='yeager',source_matches=True,source_sha256=row['source_sha256'],previous_candidate_sha256=candidate_sha(old),live_short='gammal',live_long='text',checked_at=2)
   pp=root/'DDTP-ecore-preflight-005.json';pp.write_text(json.dumps([pre]))
   receipt=dict(package=name,status='saved',account='yeager',owner_before='yeager',owner_after='yeager',source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),old_translation_sha256=candidate_sha(old),timestamp=3)
   (root/(stem+'.jsonl')).write_text(json.dumps(receipt)+'\n')
   records={name:dict(description_id=1,source_sha256=row['source_sha256'],timestamp=1)}
   rows={name:old}
   pp.write_text(json.dumps([dict(pre,source_matches=False)]))
   import_source_compared_owner_batches(root,records,rows)
   self.assertEqual(rows[name],old)
   pp.write_text(json.dumps([pre]))
   import_source_compared_owner_batches(root,records,rows)
   self.assertEqual(candidate_sha(rows[name]),candidate_sha(row))
   self.assertEqual(records[name]['description_id'],1)

if __name__=='__main__': unittest.main()
