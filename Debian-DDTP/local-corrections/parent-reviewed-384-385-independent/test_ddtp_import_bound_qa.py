import json
import sqlite3
import unittest
from unittest.mock import patch
from ddtp_import_compared_drafts import import_compared


class BoundQAImportTests(unittest.TestCase):
    def test_exact_checked_pending_draft_can_bypass_duplicate_qa(self):
        db=sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,item,status,evidence,retry,rank)')
        item=dict(package='example',description_md5='md5',original_short='Example',
                  original_long=' Description.',candidate_long=' Beskrivning.',
                  local_comparison_report='report.json')
        db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)',
                   ('example','source','candidate',json.dumps(item),'qa_pending',None,0,1))
        with patch('ddtp_import_compared_drafts.local_evidence',return_value={'manual_note':'checked'}), \
             patch('ddtp_send_parallel.validate'), \
             patch('ddtp_content_scope.requires_scope_review',return_value=False), \
             patch('ddtp_local_translate.RISK') as risk, \
             patch('ddtp_structure_gate.structure_issues',return_value=[]), \
             patch('ddtp_advisory_triage.triage',return_value={'issues':[]}), \
             patch('ddtp_workbench_semantic_stage.source_held',return_value=False), \
             patch('ddtp_workbench_semantic_stage.revision_blocked',return_value=False), \
             patch('ddtp_workbench_semantic_stage.blocked_revisions',return_value={}):
            risk.search.return_value=False
            self.assertEqual(import_compared(db,{'example':{'md5'}}),1)
        self.assertEqual(db.execute('SELECT status FROM jobs').fetchone()[0],'assistant_compared')
        db.close()

    def test_unmatched_current_source_stays_pending(self):
        db=sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,item,status,evidence,retry,rank)')
        db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)',
          ('example','s','c',json.dumps(dict(description_md5='old',local_comparison_report='r')),
           'qa_pending',None,0,1))
        self.assertEqual(import_compared(db,{'example':{'new'}}),0)
        self.assertEqual(db.execute('SELECT status FROM jobs').fetchone()[0],'qa_pending')
        db.close()


if __name__ == '__main__':
    unittest.main()
