import hashlib
import json
import sqlite3
import unittest
from ddtp_offline_review import retire_staged_source_aliases
from ddtp_queue_correct_worker import sha


class StagedAliasTests(unittest.TestCase):
    def test_only_exact_signed_staged_whitespace_alias_retired(self):
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,item,status,retry)')
        short, canonical = 'Example', ' Original description.'
        md5 = hashlib.md5((short+'\n'+canonical+'\n').encode()).hexdigest()
        def add(text, status, description_md5=md5):
            item = dict(original_short=short, original_long=text, description_md5=description_md5)
            db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,0)',
                       ('example', sha(short,text), status, json.dumps(item), status))
        add(canonical, 'staged')
        add('Original description.', 'manual_required')
        add('Different description.', 'needs_check')
        self.assertEqual(retire_staged_source_aliases(db, {'example': {md5}}), 1)
        self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='needs_check'").fetchone()[0], 1)
        db.close()

    def test_noncurrent_staged_source_does_not_retire(self):
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package,source,candidate,item,status,retry)')
        for text, status in [(' Original.', 'staged'), ('Original.', 'manual_required')]:
            item = dict(original_short='Example', original_long=text, description_md5='invalid')
            db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,0)',
                       ('example', sha('Example', text), status, json.dumps(item), status))
        self.assertEqual(retire_staged_source_aliases(db, {'example': {'invalid'}}), 0)
        db.close()


if __name__ == '__main__':
    unittest.main()
