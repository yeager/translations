import json,sqlite3,tempfile,unittest
from pathlib import Path
from unittest.mock import patch,Mock
import ddtp_offline_review as offline
import ddtp_publish_reviewed_batches as publisher

class OfflineRecoveryTests(unittest.TestCase):
 def test_unavailable_ddtss_keeps_local_jobs(self):
  with tempfile.TemporaryDirectory() as temp:
   with patch.object(offline,'SPOOL',Path(temp)):
    db=offline.connect()
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)",
      ('example','source','target',1,'release','{}','model_pending'))
    db.commit()
    with patch('ddtp_queue_correct_worker.dc.DDTSSClient') as client:
     client.return_value.get_package_statuses.side_effect=ConnectionError('offline')
     self.assertEqual(offline.promote(db,3),0)
    self.assertEqual(db.execute('SELECT status FROM jobs').fetchone()[0],'model_pending')
    db.close()

 def test_incomplete_local_comparison_cannot_submit(self):
  from ddtp_submission_readiness import offline_compared
  self.assertFalse(offline_compared(dict(package='never-exists',source_sha256='x',
    candidate_short='x',candidate_long='y')))

 def test_unknown_archive_commit_is_preserved(self):
  def git(*args,**kw):
   if args[:2]==('branch','--show-current'):return Mock(stdout='main\n')
   if args[0]=='status':return Mock(stdout='')
   if args[0]=='fetch':return Mock(stdout='')
   if args[0]=='log':return Mock(stdout='abc\tUnrelated user change\n')
   if args[0]=='diff-tree':return Mock(stdout='README.md\n')
   raise AssertionError(args)
  with patch.object(publisher,'git',side_effect=git),patch.object(publisher,'push') as push:
   with self.assertRaises(RuntimeError):publisher.sync_archive()
   push.assert_not_called()

 def test_recovers_known_archive_commit(self):
  def git(*args,**kw):
   if args[:2]==('branch','--show-current'):return Mock(stdout='main\n')
   if args[0] in ('status','fetch'):return Mock(stdout='')
   if args[0]=='log':return Mock(stdout='abc\tArchive DDTP reviewed batch 1491\n')
   if args[0]=='diff-tree':return Mock(stdout='Debian-DDTP/2026-12-31/test.json\n')
   raise AssertionError(args)
  with patch.object(publisher,'git',side_effect=git),patch.object(publisher,'push') as push:
   publisher.sync_archive()
   push.assert_called_once()

if __name__=='__main__':unittest.main()
