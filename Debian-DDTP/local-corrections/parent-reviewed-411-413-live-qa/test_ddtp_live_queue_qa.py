import sqlite3
import unittest

from ddtp_live_queue_qa import pending_rows


class PendingQATests(unittest.TestCase):
    def test_popcon_order_and_completed_revisions(self):
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.execute('CREATE TABLE audit(package, revision, data, checked)')
        db.execute('CREATE TABLE qa(revision)')
        db.executemany('INSERT INTO audit VALUES(?,?,?,?)', [
            ('low', 'a', '{"popcon_rank":900}', 1),
            ('high', 'b', '{"popcon_rank":2}', 2),
            ('done', 'c', '{"popcon_rank":1}', 3),
            ('unknown', 'd', 'invalid', 0)])
        db.execute("INSERT INTO qa VALUES ('c')")
        self.assertEqual([r[0] for r in pending_rows(db)], ['high', 'low', 'unknown'])


if __name__ == '__main__':
    unittest.main()
