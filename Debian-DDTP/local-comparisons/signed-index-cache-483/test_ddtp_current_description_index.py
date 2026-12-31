import json
import sqlite3
import unittest
from ddtp_offline_review import retire_noncurrent

class CurrentIndexTest(unittest.TestCase):
 def test_only_retire_unstaged_noncurrent_revisions(self):
  db=sqlite3.connect(':memory:')
  self.addCleanup(db.close)
  db.execute('CREATE TABLE jobs(package,source,candidate,item,status,retry)')
  for name,md5,status in [('pkg','current','model_pending'),('pkg','old','assistant_compared'),
                           ('other','old','staged')]:
   db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?)',
              (name,md5,md5,json.dumps(dict(description_md5=md5)),status,0))
  self.assertEqual(retire_noncurrent(db,{'pkg':{'current'}}),1)
  self.assertEqual(dict(db.execute('SELECT source,status FROM jobs WHERE package="pkg"')),
                   {'current':'model_pending','old':'source_not_current'})
  self.assertEqual(db.execute('SELECT status FROM jobs WHERE package="other"').fetchone()[0],'staged')

if __name__=='__main__':unittest.main()
