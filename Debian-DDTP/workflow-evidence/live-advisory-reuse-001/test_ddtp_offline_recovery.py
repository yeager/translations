import json,sqlite3,tempfile,unittest
from pathlib import Path
from unittest.mock import patch,Mock
import ddtp_offline_review as offline
import ddtp_publish_reviewed_batches as publisher

def completed_comparison(item):
 # Promotion requires both local source comparisons before probing DDTSS.
 segments=[dict(index=i,verdict='equivalent',reason='Meaning matches') for i in range(2)]
 return json.dumps(dict(status='compared',item=item,first=segments,second=segments))

class OfflineRecoveryTests(unittest.TestCase):
 def test_promote_bounds_remote_probes(self):
  with tempfile.TemporaryDirectory() as temp, patch.object(offline,'SPOOL',Path(temp)):
   db=offline.connect()
   self.addCleanup(db.close)
   for i in range(25):
    item=dict(package='example'+str(i),popcon_rank=i+1,original_short='A tool',
              original_long=' A description.',candidate_short='Ett verktyg',
              candidate_long=' En beskrivning.')
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)",
      (item['package'],'s','c',i+1,'release',json.dumps(item),'assistant_compared',
       completed_comparison(item)))
   db.commit()
   with patch('ddtp_queue_correct_worker.dc.DDTSSClient') as client, \
        patch('ddtp_offline_live_lookup.lookup',side_effect=RuntimeError('deferred')) as lookup, \
        patch.object(offline,'archive_batches',return_value=[]):
    client.return_value.get_package_statuses.return_value={'pending_review':[]}
    self.assertEqual(offline.promote(db,3),0)
    self.assertEqual(lookup.call_count,3)

 def test_promotion_prefers_identified_without_starving_unknown(self):
  rows=[(str(i),'s','c',dict(popcon_rank=i,description_id=(i if i>3 else None)))
        for i in range(1,8)]
  self.assertEqual([r[0] for r in offline.promotion_order(rows,6)],
                   ['4','5','1','6','7','2'])

 def test_unrelated_model_rationale_cannot_count_as_a_pass(self):
  from ddtp_workbench_semantic_stage import comparison_metadata
  item=dict(original_short='A tool',candidate_short='Ett verktyg',
            original_long=' A description.',candidate_long=' En beskrivning.')
  good=[dict(index=i,verdict='equivalent',reason='Meaning matches') for i in range(2)]
  bad=[dict(good[0],reason='Meaning matches 快'),good[1]]
  self.assertTrue(comparison_metadata(dict(item=item,status='compared',
                  first=good,second=good))['second_pass_checked'])
  self.assertFalse(comparison_metadata(dict(item=item,status='compared',
                   first=good,second=bad))['second_pass_checked'])

 def test_promote_cannot_revive_superseded_revision(self):
  with tempfile.TemporaryDirectory() as temp, patch.object(offline,'SPOOL',Path(temp)):
   db=offline.connect()
   self.addCleanup(db.close)
   item=dict(package='example',popcon_rank=1,source_sha256='source',
             original_short='A tool',original_long=' A description.',
             candidate_short='Ett verktyg',candidate_long=' En beskrivning.')
   db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)",
      ('example','source','target',1,'release',json.dumps(item),'assistant_compared',
       completed_comparison(item)))
   db.commit()
   def supersede(*args,**kwargs):
    with db:db.execute("UPDATE jobs SET status='superseded'")
    return 123,False
   with patch('ddtp_queue_correct_worker.dc.DDTSSClient') as client, \
        patch('ddtp_offline_live_lookup.lookup',side_effect=supersede), \
        patch('ddtp_send_parallel.validate'), patch.object(offline,'archive_batches',return_value=[]), \
        patch.object(offline,'source_held',return_value=False), \
        patch.object(offline,'revision_blocked',return_value=False), \
        patch.object(offline,'blocked_revisions',return_value=set()), \
        patch.object(offline,'stage') as stage, patch.object(offline.time,'sleep'):
    client.return_value.get_package_statuses.return_value={'pending_review':[]}
    self.assertEqual(offline.promote(db,3),0)
    stage.assert_not_called()
   self.assertEqual(db.execute('SELECT status FROM jobs').fetchone()[0],'superseded')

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
