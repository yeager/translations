import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from ddtp_enqueue_structured import qa_warning_hold, pending_qa_revision
from ddtp_queue_correct_worker import sha,candidate_sha


class WarningHoldTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.root=Path(self.tmp.name);self.db=sqlite3.connect(':memory:')
  self.addCleanup(self.db.close)
  self.db.execute('create table jobs(package,source,candidate,item,status,evidence)')
  self.item=dict(package='example',original_short='tool',original_long=' text',
                 candidate_short='verktyg',candidate_long=' text på svenska')
  self.source=sha('tool',' text');self.item['source_sha256']=self.source
  self.old=candidate_sha(self.item)
  self.warning=[dict(rule='typo',message='check')]
  batch=self.root/'batch.json';batch.write_text(json.dumps([self.item]))
  self.report=self.root/'batch-alla-granskningar.json'
  self.qa=dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
   rows=[dict(package='example',source_sha256=self.source,candidate_sha256=self.old,
              all_five_reports_current=True,lint_errors=[],lint_warnings=self.warning)])
  self.report.write_text(json.dumps(self.qa))
  self.evidence=dict(qa_report=str(self.report),qa_warnings=self.warning,format_problem=None)
  self.db.execute('insert into jobs values(?,?,?,?,?,?)',('example',self.source,self.old,
   json.dumps(self.item),'needs_check',json.dumps(self.evidence)))

 def test_exact_warning_hold_only(self):
  self.assertEqual(qa_warning_hold(self.db,'example',self.source,'new',self.root),self.old)
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,self.old,self.root))
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,'new',self.root/'other'))

 def test_stale_report_and_active_revision_rejected(self):
  self.qa['batch_sha256']='bad';self.report.write_text(json.dumps(self.qa))
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,'new',self.root))
  self.setUp_active()
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,'new',self.root))

 def setUp_active(self):
  self.db.execute('insert into jobs values(?,?,?,?,?,?)',('example',self.source,'other','{}','staged','{}'))

 def test_pending_requires_unreviewed_structured_exact_qa(self):
  self.item['structured_list_source_bound']=True
  self.db.execute("update jobs set status='model_pending',item=?",(json.dumps(self.item),))
  self.assertEqual(pending_qa_revision(self.db,'example',self.source,'new',self.root),self.old)
  self.evidence['first']=[{'verdict':'equivalent'}]
  self.db.execute('update jobs set evidence=?',(json.dumps(self.evidence),))
  self.assertIsNone(pending_qa_revision(self.db,'example',self.source,'new',self.root))

 def test_live_and_format_holds_rejected(self):
  self.item['live_source_checked']=True
  self.db.execute('update jobs set item=?',(json.dumps(self.item),))
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,'new',self.root))
  self.item['live_source_checked']=False;self.evidence['format_problem']='invalid'
  self.db.execute('update jobs set item=?,evidence=?',(json.dumps(self.item),json.dumps(self.evidence)))
  self.assertIsNone(qa_warning_hold(self.db,'example',self.source,'new',self.root))
