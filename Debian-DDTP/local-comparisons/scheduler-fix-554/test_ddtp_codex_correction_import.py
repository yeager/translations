import hashlib,json,tempfile,unittest
from pathlib import Path
from ddtp_current_submitted_revisions import import_codex_owner_corrections
from ddtp_queue_correct_worker import sha,candidate_sha

class CodexCorrectionTests(unittest.TestCase):
 def test_import_requires_exact_prior_and_verified_receipt(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);stem='DDTP-codex-example-001'
   old=dict(package='example',original_short='Source',original_long='Text',
            source_sha256=sha('Source','Text'),candidate_short='Gammal',candidate_long='Texten')
   row=dict(old,candidate_short='Ny')
   batch=root/(stem+'.json');batch.write_text(json.dumps([row]))
   qa=dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),rows=[
    dict(package='example',source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
         all_five_reports_current=True,lint_errors=[])])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(qa))
   proof=dict(package='example',source_sha256=row['source_sha256'],
              previous_candidate_sha256=candidate_sha(old),candidate_sha256=candidate_sha(row),
              method='local_assistant_source_comparison',note='Compared source')
   (root/(stem+'-evidence.json')).write_text(json.dumps([proof]))
   receipt=dict(package='example',source_sha256=row['source_sha256'],
    candidate_sha256=candidate_sha(row),description_id=12,account='yeager',
    status='saved_verified',timestamp=20)
   (root/(stem+'-submissions.jsonl')).write_text(json.dumps(receipt)+'\n')
   records={'example':dict(description_id=12,source_sha256=row['source_sha256'],timestamp=10)}
   rows={'example':old}
   import_codex_owner_corrections(root,records,rows)
   self.assertEqual(candidate_sha(rows['example']),candidate_sha(row))
   rows={'example':dict(old,candidate_short='Annan')}
   records={'example':dict(description_id=12,source_sha256=row['source_sha256'],timestamp=10)}
   import_codex_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'Annan')

   receipt.update(owner_before='yeager',owner_after='yeager',
                  old_translation_sha256=proof['previous_candidate_sha256'],
                  live_before={'unexpected':'shape'})
   (root/(stem+'-submissions.jsonl')).write_text(json.dumps(receipt)+'\n')
   import_codex_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'Annan')
