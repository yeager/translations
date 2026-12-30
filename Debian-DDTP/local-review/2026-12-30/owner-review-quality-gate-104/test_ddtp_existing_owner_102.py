import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ddtp_current_submitted_revisions import import_existing_owner_readbacks
from ddtp_queue_correct_worker import sha,candidate_sha

class ExistingOwnerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.addCleanup(self.tmp.cleanup)
  self.root=Path(self.tmp.name)
  old=dict(package='example',original_short='Source',original_long=' Text',
           candidate_short='Gammal',candidate_long=' Text')
  old['source_sha256']=sha(old['original_short'],old['original_long'])
  folder=self.root/'.ddtp-signed-qa'/'release';folder.mkdir(parents=True)
  raw=json.dumps([old]).encode();(folder/'inventory.json').write_bytes(raw)
  self.row=dict(old,description_id=12,candidate_short='Ny',release_sha256='release',
   signed_inventory='inventory.json',signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
   signed_previous_sha256=candidate_sha(old))
  self.receipt=dict(package='example',account='yeager',owner_after='yeager',description_id=12,
   status='existing_owner_live_readback',timestamp=10,source_sha256=old['source_sha256'],
   candidate_sha256=candidate_sha(self.row))
  self.qa=dict(package='example',all_five_reports_current=True,lint_errors=[],
   source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(self.row))
 def write(self):
  raw=json.dumps([self.row]).encode()
  (self.root/'DDTP-existing-owner-102.json').write_bytes(raw)
  (self.root/'DDTP-existing-owner-102.jsonl').write_text(json.dumps(self.receipt)+'\n')
  (self.root/'DDTP-existing-owner-102-alla-granskningar.json').write_text(json.dumps(dict(
   batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[self.qa])))
 def test_import(self):
  self.write();records={};rows={}
  import_existing_owner_readbacks(self.root,records,rows)
  self.assertEqual(records['example']['verification'],'existing_owner_live_readback')
 def test_reject_wrong_owner_and_stale_qa(self):
  for key in ('owner_after','candidate_sha256','description_id'):
   original=self.receipt[key];self.receipt[key]='wrong';self.write()
   records={};rows={};import_existing_owner_readbacks(self.root,records,rows)
   self.assertFalse(records);self.receipt[key]=original
  self.qa['lint_errors']=['error'];self.write()
  records={};import_existing_owner_readbacks(self.root,records,{})
  self.assertFalse(records)
 def test_quality_gate_includes_existing_owner_batch(self):
  from unittest.mock import patch
  from ddtp_current_submitted_revisions import review_quality_rows
  self.write()
  with patch('ddtp_surface_language.issues',return_value=[]):
   result=review_quality_rows(self.root,{'example':self.row})
  self.assertIn('example',result)

if __name__=='__main__':unittest.main()
