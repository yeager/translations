import sqlite3
import unittest
from ddtp_offline_review import defer_empty_promotion_pages, promotion_order


class CachedPromotionTests(unittest.TestCase):
    def test_fresh_empty_and_mismatched_ids_deferred(self):
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.execute('CREATE TABLE jobs(package,source,candidate,status,retry)')
        rows = [(n,'s','c',dict(popcon_rank=i,description_id=d))
                for i,(n,d) in enumerate([('empty',None),('mismatch',7),('ready',8),('unknown',None)])]
        db.executemany("INSERT INTO jobs VALUES(?,?,?,'assistant_compared',0)",[r[:3] for r in rows])
        pages = {'empty':([],100),'mismatch':(['9'],100),'ready':(['8'],100)}
        kept = defer_empty_promotion_pages(db,rows,pages,now=200)
        self.assertEqual([r[0] for r in kept],['ready','unknown'])
        self.assertGreater(db.execute("SELECT retry FROM jobs WHERE package='empty'").fetchone()[0],200)

    def test_available_pages_preferred_and_duplicates_do_not_consume_slots(self):
        rows = [(n,'s','c',dict(popcon_rank=i)) for i,n in enumerate(['a','a','b','c','d'],1)]
        selected = promotion_order(rows,3,{'b','c'})
        self.assertEqual([r[0] for r in selected],['b','c','a'])
