import json
import sqlite3
import unittest
from ddtp_enqueue_structured import unreviewed_qa_pending
from ddtp_queue_correct_worker import sha, candidate_sha


class UntouchedPendingTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.execute('CREATE TABLE jobs(package,source,candidate,item,status,evidence)')
        self.row = dict(original_short='A', original_long='B', candidate_short='C',
                        candidate_long='D', structured_list_source_bound=True,
                        live_source_checked=False, language_checked=False,
                        second_pass_checked=False)
        self.source = self.row['source_sha256'] = sha('A','B')
        self.candidate = candidate_sha(self.row)

    def insert(self, row=None, status='qa_pending', evidence=None):
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?)',
                        ('pkg',self.source,self.candidate,json.dumps(row or self.row),status,evidence))

    def check(self, new='new'):
        return unreviewed_qa_pending(self.db,'pkg',self.source,new)

    def tearDown(self):
        self.db.close()

    def test_only_untouched_exact_revision(self):
        self.insert()
        self.assertEqual(self.check(),self.candidate)
        self.assertIsNone(self.check(self.candidate))

    def test_reviewed_or_live_never_replaced(self):
        for field in ('live_source_checked','language_checked','second_pass_checked'):
            with self.subTest(field=field):
                self.db.execute('DELETE FROM jobs')
                self.insert(dict(self.row, **{field:True}))
                self.assertIsNone(self.check())
        self.db.execute('DELETE FROM jobs')
        self.insert(evidence='{"review":"present"}')
        self.assertIsNone(self.check())

    def test_competing_job_or_changed_source_rejected(self):
        self.insert()
        self.insert(status='model_pending')
        self.assertIsNone(self.check())
        self.db.execute('DELETE FROM jobs')
        self.insert(dict(self.row, original_long='changed'))
        self.assertIsNone(self.check())
