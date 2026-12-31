import sqlite3
import unittest

from ddtp_offline_review import exclude_pending_promotions, promotion_order


class PendingPromotionTest(unittest.TestCase):
    def test_pending_does_not_consume_slots(self):
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,status,retry)')
        rows = [(name, 's', 'c', {'popcon_rank': rank, 'description_id': rank})
                for rank, name in enumerate(('pending', 'ready', 'next'), 1)]
        db.executemany("INSERT INTO jobs VALUES(?,?,?,'assistant_compared',0)",
                       [(r[0], r[1], r[2]) for r in rows])
        remaining = exclude_pending_promotions(db, rows, {'pending'}, now=100)
        self.assertEqual(promotion_order(remaining, 1)[0][0], 'ready')
        self.assertEqual(db.execute("SELECT retry FROM jobs WHERE package='pending'").fetchone()[0], 3700)
        self.assertEqual(db.execute("SELECT retry FROM jobs WHERE package='ready'").fetchone()[0], 0)
        db.close()


if __name__ == '__main__':
    unittest.main()
