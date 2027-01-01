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

class ExactPromotionTests(unittest.TestCase):
    def test_exact_unpublished_matches_precede_available_ids(self):
        rows = [('other','s','c',dict(popcon_rank=1)),
                ('exact','s','c',dict(popcon_rank=9))]
        self.assertEqual(promotion_order(rows,1,{'other'},{('exact','s','c')})[0][0],'exact')

    def test_cached_source_match_only(self):
        import json,tempfile,time
        from pathlib import Path
        from ddtp_offline_review import cached_exact_promotion_rows
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'lookup.db'
            with sqlite3.connect(path) as db:
                db.execute('CREATE TABLE description_pages(id,parsed,fetched)')
                db.executemany('INSERT INTO description_pages VALUES(?,?,?)',[
                    ('1',json.dumps(['short','long',False]),time.time()),
                    ('2',json.dumps(['short','other',False]),time.time())])
            item=dict(original_short='short',original_long='long')
            rows=[('a','s','c',item),('b','s','c',item)]
            pages={'a':(['1'],0),'b':(['2'],0)}
            self.assertEqual(cached_exact_promotion_rows(rows,pages,path),{('a','s','c')})
