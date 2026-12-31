import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_export_reviewed_batch as export
from ddtp_queue_correct_worker import sha,candidate_sha

class OfflineExportTest(unittest.TestCase):
 def test_requires_exact_staged_revision_and_two_passes(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/'.ddtp-offline-review').mkdir()
   row=dict(package='example',original_short='Source',original_long=' Text.',
            candidate_short='Källa',candidate_long=' Text.')
   row['source_sha256']=sha(row['original_short'],row['original_long'])
   digest=candidate_sha(row)
   entry=dict(package='example',source_sha256=row['source_sha256'],
              candidate_sha256=digest,item=row,status='compared',
              model='qwen3-local',protocol='test',first=[],second=[])
   db=sqlite3.connect(root/'.ddtp-offline-review/queue.sqlite3')
   db.execute('CREATE TABLE jobs(package,source,candidate,status,evidence)')
   db.execute('INSERT INTO jobs VALUES(?,?,?,?,?)',('example',row['source_sha256'],digest,'staged',json.dumps(entry)))
   db.commit();db.close()
   with patch.object(export,'ROOT',root),patch('ddtp_workbench_semantic_stage.comparison_metadata',
                                              return_value={'second_pass_checked':True}):
    self.assertIsNotNone(export.offline_comparison(row))
    self.assertIsNone(export.offline_comparison(dict(row,candidate_short='Annat')))
   with patch.object(export,'ROOT',root),patch('ddtp_workbench_semantic_stage.comparison_metadata',
                                              return_value={'second_pass_checked':False}):
    self.assertIsNone(export.offline_comparison(row))
