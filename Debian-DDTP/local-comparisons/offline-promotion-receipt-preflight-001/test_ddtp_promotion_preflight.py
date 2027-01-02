import json
import tempfile
import sqlite3
import unittest
from pathlib import Path

from ddtp_promotion_preflight import classify, defer_unreceipted, latest_receipts


class PromotionPreflightTests(unittest.TestCase):
    def test_only_archived_changed_source_without_verified_receipt_defers(self):
        rows=[('new','s1','c',{}),('same','s2','c',{}),
              ('changed','s3','c',{}),('saved','s4','c',{})]
        archive={'same':{'s2'},'changed':{'older'},'saved':{'older'}}
        receipts={'changed':{'status':'attempt_started'},
                  'saved':{'status':'saved_verified'}}
        allowed,deferred=classify(rows,archive,receipts)
        self.assertEqual([x[0] for x in allowed],['new','same','saved'])
        self.assertEqual(deferred,[('changed','s3','c')])

    def test_latest_complete_journal_record_controls_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'journal.jsonl'
            path.write_text(json.dumps({'package':'p','status':'saved_verified'})+'\n'
                            +json.dumps({'package':'p','status':'fetch_conflict'})+'\n'
                            +'{"package":"incomplete"')
            self.assertEqual(latest_receipts(path)['p']['status'],'fetch_conflict')
            self.assertNotIn('incomplete',latest_receipts(path))

    def test_defer_is_bounded_and_preserves_valid_path(self):
        db=sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,status TEXT,retry REAL)')
        db.executemany('INSERT INTO jobs VALUES(?,?,?,?,?)',[
            ('blocked','new','c','assistant_compared',0),
            ('valid','new','c','assistant_compared',0),
            ('held','new','c','needs_check',0)])
        rows=[('blocked','new','c',{}),('valid','new','c',{}),('held','new','c',{})]
        allowed,count=defer_unreceipted(db,rows,{'blocked':{'old'},'valid':{'old'},
            'held':{'old'}},{'valid':{'status':'saved_verified'}},now=100)
        self.assertEqual(count,2)
        self.assertEqual([r[0] for r in allowed],['valid'])
        self.assertEqual(db.execute('SELECT retry FROM jobs WHERE package="blocked"').fetchone()[0],3700)
        self.assertEqual(db.execute('SELECT retry FROM jobs WHERE package="valid"').fetchone()[0],0)
        self.assertEqual(db.execute('SELECT retry FROM jobs WHERE package="held"').fetchone()[0],0)


if __name__=='__main__':unittest.main()
