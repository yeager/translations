import json
import sqlite3
import time
import unittest
from ddtp_offline_review import pending_manual_comparisons, waiting_for_separate_pass


class ReviewSelectionTests(unittest.TestCase):
    def test_completed_and_deferred_rows_do_not_hide_pending(self):
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,item,status,retry,evidence,rank)')
        completed = json.dumps({'manual_note':'reviewed','separate_local_comparison':{'passed':True}})
        db.executemany('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)',
            [(f'old{i}','s','c','{}','assistant_compared',0,completed,i) for i in range(1100)])
        for name, retry in [('waiting',0),('later',time.time()+3600)]:
            db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?)',
                (name,'s','c','{}','assistant_compared',retry,json.dumps({'manual_note':'reviewed'}),2000))
        self.assertEqual([r[0] for r in pending_manual_comparisons(db)], ['waiting'])
        db.close()

    def test_imported_draft_requires_complete_separate_pass(self):
        self.assertTrue(waiting_for_separate_pass({'local_comparison_report_sha256':'abc'}))
        self.assertTrue(waiting_for_separate_pass({'manual_note':'first comparison'}))
        self.assertFalse(waiting_for_separate_pass({}))


if __name__ == '__main__':
    unittest.main()
