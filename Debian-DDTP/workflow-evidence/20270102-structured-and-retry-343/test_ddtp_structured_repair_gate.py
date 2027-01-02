import json
import sqlite3
import unittest
from unittest.mock import patch
from ddtp_offline_repair import repair
from ddtp_queue_correct_worker import sha

class StructuredRepairGateTest(unittest.TestCase):
    def test_no_general_rewrite_for_structured_source(self):
        item=dict(package='example',original_short='A library',
                  original_long=' A list:\n - first\n - second',
                  candidate_short='Ett bibliotek',candidate_long=' En lista:',popcon_rank=1)
        source=sha(item['original_short'],item['original_long'])
        db=sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,status,evidence,release,retry)')
        db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?)',
                   ('example',source,'candidate','needs_check','{}','release',0))
        with patch('ddtp_offline_repair.preferred_revision',return_value=None), \
             patch('ddtp_offline_repair.source_held',return_value=False), \
             patch('ddtp_offline_repair.restore_list_identifiers',return_value=None), \
             patch('ddtp_offline_repair.repair_chunk',return_value=None), \
             patch('ddtp_offline_repair.propose') as general:
            self.assertEqual(repair(db,('example',source,'candidate',item)),'manual_required')
            general.assert_not_called()
        self.assertEqual(db.execute('SELECT status FROM jobs').fetchone()[0],'manual_required')
        db.close()

if __name__ == '__main__':
    unittest.main()
