import json
import sqlite3
import unittest
from unittest.mock import patch

import ddtp_offline_repair as repair
from ddtp_queue_correct_worker import sha,candidate_sha


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package,source,candidate,rank,release,item,status,evidence,retry DEFAULT 0, PRIMARY KEY(package,source,candidate))')
        self.item=dict(package='example',popcon_rank=1,original_short='A tool',
                       original_long=' A useful tool.',candidate_short='Ett verktyg',
                       candidate_long=' Ett dåligt verktyg.')
        self.row=('example',sha(self.item['original_short'],self.item['original_long']),
                  candidate_sha(self.item),self.item)
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)',
                        (*self.row[:3],1,'release',json.dumps(self.item),'needs_check','{}',0))
        self.db.commit()

    def test_repair_returns_to_full_qa(self):
        with patch.object(repair,'source_held',return_value=False), \
             patch.object(repair,'requires_scope_review',return_value=False), \
             patch.object(repair,'source_list_markers',return_value=False), \
             patch.object(repair,'propose',return_value=['Ett verktyg','Ett användbart verktyg.']), \
             patch.object(repair,'triage',return_value={'issues':[]}), \
             patch.object(repair,'surface_issues',return_value=[]):
            self.assertEqual(repair.repair(self.db,self.row),'qa_pending')
        self.assertEqual(dict(self.db.execute('SELECT status,count(*) FROM jobs GROUP BY status')),
                         {'qa_pending':1,'superseded':1})

    def test_unchanged_repair_requires_manual_review(self):
        with patch.object(repair,'source_held',return_value=False), \
             patch.object(repair,'requires_scope_review',return_value=False), \
             patch.object(repair,'source_list_markers',return_value=False), \
             patch.object(repair,'propose',return_value=['Ett verktyg','Ett dåligt verktyg.']):
            self.assertEqual(repair.repair(self.db,self.row),'manual_required')
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0],'manual_required')


if __name__=='__main__':unittest.main()
