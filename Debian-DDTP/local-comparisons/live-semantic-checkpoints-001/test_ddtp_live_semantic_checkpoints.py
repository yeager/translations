import sqlite3
import unittest
from unittest.mock import patch

from ddtp_live_semantic_review import checkpointed_pass


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.db.execute('CREATE TABLE passes(version,revision,account,source,candidate,data,checked,'
                        'PRIMARY KEY(version,revision,account))')
        self.row=dict(package='example',original_short='source',original_long=' body',
                      candidate_short='mål',candidate_long=' text')
        self.group=[('rev',0,self.row,{})]

    def tearDown(self):
        self.db.close()

    def test_exact_pass_reused_but_other_account_and_revision_are_not(self):
        answer={'example':[dict(index=0,verdict='equivalent',reason='source / mål')]}
        with patch('ddtp_live_semantic_review.compare_batch',return_value=answer) as compare:
            checkpointed_pass(self.db,self.group,'yeager')
            checkpointed_pass(self.db,self.group,'yeager')
            self.assertEqual(compare.call_count,1)
            checkpointed_pass(self.db,self.group,'malin')
            self.assertEqual(compare.call_count,2)
            self.row['candidate_short']='changed'
            checkpointed_pass(self.db,self.group,'yeager')
            self.assertEqual(compare.call_count,3)

    def test_failed_second_pass_does_not_lose_first(self):
        answer={'example':[dict(index=0,verdict='equivalent',reason='source / mål')]}
        with patch('ddtp_live_semantic_review.compare_batch',
                   side_effect=[answer,TimeoutError('timed out'),answer]) as compare:
            checkpointed_pass(self.db,self.group,'yeager')
            with self.assertRaises(TimeoutError): checkpointed_pass(self.db,self.group,'malin')
            checkpointed_pass(self.db,self.group,'yeager')
            checkpointed_pass(self.db,self.group,'malin')
            self.assertEqual(compare.call_count,3)
