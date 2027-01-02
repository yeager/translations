import json
import sqlite3
import unittest
from unittest.mock import patch
from ddtp_intake_direct_corrections import apply
from ddtp_queue_correct_worker import candidate_sha, sha


class DirectCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package,source,candidate,rank,release,item,status,retry DEFAULT 0,evidence TEXT)')
        self.old = dict(package='example', original_short='Example', original_long=' Description.',
                        candidate_short='Exempel', candidate_long=' Beskrivning.',
                        live_source_checked=False)
        self.old['source_sha256'] = sha(self.old['original_short'], self.old['original_long'])
        self.new = dict(self.old, candidate_short='Ett exempel', popcon_rank=1)
        source = self.old['source_sha256']
        evidence = dict(source_sha256=source, candidate_sha256=candidate_sha(self.old),
                        status='local_assistant_compared', independent_account_review=False)
        self.db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)',
                        ('example', source, candidate_sha(self.old), 1, 'release',
                         json.dumps(self.old), 'assistant_compared', 0, json.dumps(evidence)))
        self.db.commit()

    @patch('ddtp_intake_direct_corrections.source_held', return_value=False)
    @patch('ddtp_intake_direct_corrections.revision_blocked', return_value=False)
    def test_exact_unlive_replacement_is_idempotent(self, *_):
        self.assertEqual(apply(self.db, [(self.old, self.new)], 'release', True), [('example', 'replaced')])
        self.assertEqual(apply(self.db, [(self.old, self.new)], 'release', True), [('example', 'preserved')])
        self.assertEqual(dict(self.db.execute('SELECT status,count(*) FROM jobs GROUP BY status')),
                         {'qa_pending': 1, 'superseded': 1})

    @patch('ddtp_intake_direct_corrections.source_held', return_value=True)
    def test_new_hold_prevents_mutation(self, *_):
        self.assertEqual(apply(self.db, [(self.old, self.new)], 'release', True),
                         [('example', 'blocked_new_hold')])
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0], 'assistant_compared')

    @patch('ddtp_intake_direct_corrections.source_held', return_value=False)
    @patch('ddtp_intake_direct_corrections.revision_blocked', return_value=False)
    def test_live_predecessor_cannot_be_replaced(self, *_):
        self.db.execute('UPDATE jobs SET item=?', (json.dumps(dict(self.old, live_source_checked=True)),))
        self.db.commit()
        self.assertEqual(apply(self.db, [(self.old, self.new)], 'release', True),
                         [('example', 'blocked_unverified_predecessor')])
