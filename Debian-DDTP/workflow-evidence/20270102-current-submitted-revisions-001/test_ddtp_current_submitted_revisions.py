from ddtp_queue_correct_worker import candidate_sha
import unittest
from ddtp_current_submitted_revisions import merge_targeted
from ddtp_queue_correct_worker import sha,candidate_sha

class CurrentSubmittedTest(unittest.TestCase):
 def test_future_live_language_batch_requires_readback(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_queue_owner_corrections
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); stem='DDTP-live-language-corrections-008'
   new=dict(self.new,translation_sha256=candidate_sha(self.old))
   raw=json.dumps([new]).encode()
   (root/(stem+'.json')).write_bytes(raw)
   q=dict(package='example',source_sha256=new['source_sha256'],
          candidate_sha256=candidate_sha(new),all_five_reports_current=True,lint_errors=[])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(dict(
       batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   receipt=dict(self.receipt,description_id=12,readback_verified=False)
   journal=root/(stem+'.corrections.jsonl')
   journal.write_text(json.dumps(receipt)+'\n')
   records={'example':dict(self.record)}; rows={'example':self.old}
   import_queue_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'gammal')
   receipt['readback_verified']=True
   journal.write_text(json.dumps(receipt)+'\n')
   import_queue_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'ny')

 def test_queue_owner_correction_requires_verified_readback(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_queue_owner_corrections
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); stem='DDTP-example-correction-561'
   new=dict(self.new,translation_sha256=candidate_sha(self.old))
   raw=json.dumps([new]).encode()
   (root/(stem+'.json')).write_bytes(raw)
   q=dict(package='example',source_sha256=new['source_sha256'],
          candidate_sha256=candidate_sha(new),all_five_reports_current=True,lint_errors=[])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(dict(
       batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   receipt=dict(self.receipt,description_id=12,readback_verified=False)
   journal=root/(stem+'.corrections.jsonl')
   journal.write_text(json.dumps(receipt)+'\n')
   records={'example':dict(self.record)}; rows={'example':self.old}
   import_queue_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'gammal')
   receipt['readback_verified']=True
   journal.write_text(json.dumps(receipt)+'\n')
   import_queue_owner_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'ny')
   self.assertEqual(records['example']['status'],'saved_verified')

 def test_language_correction_requires_matching_prior_and_qa(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_reviewed_language_corrections
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); stem='DDTP-batch473-language-correction-001'
   new=dict(self.new,translation_sha256=candidate_sha(self.old))
   raw=json.dumps([new]).encode()
   (root/(stem+'.json')).write_bytes(raw)
   q=dict(package='example',source_sha256=new['source_sha256'],
          candidate_sha256=candidate_sha(new),all_five_reports_current=True,lint_errors=[])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(dict(
       batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   receipt=dict(self.receipt,description_id=12,old_translation_sha256=candidate_sha(self.old))
   (root/(stem+'.jsonl')).write_text(json.dumps(receipt)+'\n')
   records={'example':dict(self.record,source_sha256=new['source_sha256'])}
   rows={'example':self.old}
   import_reviewed_language_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'ny')

 def test_perl_owner_readback_requires_current_qa(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_observed_readbacks
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); name='libfile-next-perl'; stem='DDTP-perl-existing-owner-readbacks-170'
   old=dict(self.old,package=name)
   new=dict(self.new,package=name,description_id=12,previous_sha256=candidate_sha(old))
   raw=json.dumps([new]).encode()
   (root/(stem+'.json')).write_bytes(raw)
   receipt=dict(package=name,status='existing_owner_live_readback',account='yeager',
       owner_after='yeager',description_id=12,source_sha256=old['source_sha256'],
       candidate_sha256=candidate_sha(new),previous_candidate_sha256=candidate_sha(old),timestamp=20)
   (root/(stem+'.jsonl')).write_text(json.dumps(receipt)+'\n')
   qa=dict(batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[dict(package=name,
       source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(new),
       all_five_reports_current=False,lint_errors=[])])
   report=root/(stem+'-alla-granskningar.json')
   report.write_text(json.dumps(qa))
   records={name:dict(self.record)}; rows={name:old}
   import_observed_readbacks(root,records,rows,'perl170')
   self.assertEqual(rows[name]['candidate_short'],'gammal')
   qa['rows'][0]['all_five_reports_current']=True
   report.write_text(json.dumps(qa))
   import_observed_readbacks(root,records,rows,'perl170')
   self.assertEqual(rows[name]['candidate_short'],'ny')
   self.assertEqual(records[name]['status'],'saved_verified')

 def setUp(self):
  self.old=dict(package='example',original_short='source',original_long='text',
                candidate_short='gammal',candidate_long='texten')
  self.old['source_sha256']=sha('source','text')
  self.new=dict(self.old,candidate_short='ny',previous_sha256=candidate_sha(self.old))
  self.record=dict(source_sha256=self.old['source_sha256'],description_id=12,timestamp=10)
  self.receipt=dict(package='example',status='saved',account='yeager',owner_after='yeager',
                    source_sha256=self.old['source_sha256'],candidate_sha256=candidate_sha(self.new),timestamp=20)
 def merge(self):
  return merge_targeted({'example':self.record},{'example':self.old},[self.new],[self.receipt])
 def test_exact_newer_owner_revision(self):
  records,rows=self.merge()
  self.assertEqual(records['example']['description_id'],12)
  self.assertEqual(rows['example']['candidate_short'],'ny')
 def test_reject_stale_or_different_owner(self):
  self.receipt['owner_after']='other'
  self.assertEqual(self.merge()[1]['example']['candidate_short'],'gammal')
  self.receipt['owner_after']='yeager'
  self.new['previous_sha256']='different'
  self.assertEqual(self.merge()[1]['example']['candidate_short'],'gammal')
 def test_signed_correction_requires_exact_readback(self):
  from ddtp_current_submitted_revisions import merge_signed_live_correction
  old=self.old
  row=dict(self.new, description_id=42, previous_sha256=candidate_sha(old),
           signed_previous_sha256=candidate_sha(old), translation_sha256=candidate_sha(old))
  receipt=dict(self.receipt, package='example', account='yeager', owner_after='yeager',
               status='saved', description_id=42, source_sha256=row['source_sha256'],
               candidate_sha256=candidate_sha(row), previous_sha256=candidate_sha(old))
  signed=dict(old, original_short=row['original_short'], original_long=row['original_long'])
  records,rows={},{}
  self.assertFalse(merge_signed_live_correction(records,rows,row,dict(receipt,status='attempt_started'),signed))
  self.assertTrue(merge_signed_live_correction(records,rows,row,receipt,signed))
  self.assertEqual(records['example']['status'],'saved_verified')


class HeaderImportTest(unittest.TestCase):
 def test_header_import_requires_exact_saved_receipt(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_header_public_corrections
  old=dict(package='example',original_short='source',original_long='text',
           candidate_short='gammal',candidate_long='texten')
  old['source_sha256']=sha('source','text')
  new=dict(old,candidate_short='ny')
  source=old['source_sha256']; candidate=candidate_sha(new)
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); batch=root/'DDTP-header-public-corrections.json'
   raw=json.dumps([new]).encode(); batch.write_bytes(raw)
   q=dict(package='example',source_sha256=source,candidate_sha256=candidate,
          all_five_reports_current=True,lint_errors=[])
   batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(
       dict(batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   proof=dict(package='example',source_sha256=source,previous_candidate_sha256=candidate_sha(old),
              candidate_sha256=candidate,method='local_assistant_source_comparison',note='Compared')
   (root/'DDTP-header-public-correction-evidence.json').write_text(json.dumps([proof]))
   receipt=dict(package='example',source_sha256=source,candidate_sha256=candidate,
                account='yeager',description_id=12,timestamp=20,status='attempt_started')
   log=root/'DDTP-header-public-submissions.jsonl'
   log.write_text(json.dumps(receipt)+'\n')
   records={'example':dict(source_sha256=source,description_id=12,timestamp=10)}
   rows={'example':old}
   import_header_public_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'gammal')
   log.write_text(json.dumps(dict(receipt,status='saved_verified'))+'\n')
   import_header_public_corrections(root,records,rows)
   self.assertEqual(rows['example']['candidate_short'],'ny')

class ReflowOwnerImportTest(unittest.TestCase):
 def test_kde_owner_save_without_embedded_id(self):
  import hashlib,json,tempfile
  from pathlib import Path
  from ddtp_current_submitted_revisions import import_reflow_owner_correction
  name='libkf5itemviews5'
  old=dict(package=name,original_short='source',original_long='text',
           candidate_short='gammal',candidate_long='texten')
  old['source_sha256']=sha('source','text')
  new=dict(old,candidate_short='ny')
  source=old['source_sha256']
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); stem='DDTP-kf5itemviews-owner-correction-001'
   raw=json.dumps([new]).encode(); (root/(stem+'.json')).write_bytes(raw)
   q=dict(package=name,source_sha256=source,candidate_sha256=candidate_sha(new),
          all_five_reports_current=True,lint_errors=[])
   (root/(stem+'-alla-granskningar.json')).write_text(json.dumps(
      dict(batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[q])))
   receipt=dict(package=name,status='saved',account='yeager',owner_before='yeager',
                owner_after='other',source_sha256=source,candidate_sha256=candidate_sha(new),
                old_translation_sha256=candidate_sha(old),timestamp=20)
   log=root/(stem+'.jsonl')
   records={name:dict(description_id=12,timestamp=10)}; rows={name:old}
   log.write_text(json.dumps(receipt)+'\n')
   import_reflow_owner_correction(root,records,rows)
   self.assertEqual(rows[name]['candidate_short'],'gammal')
   log.write_text(json.dumps(dict(receipt,owner_after='yeager'))+'\n')
   import_reflow_owner_correction(root,records,rows)
   self.assertEqual(rows[name]['candidate_short'],'ny')
   self.assertEqual(records[name]['description_id'],12)

if __name__=='__main__':unittest.main()
