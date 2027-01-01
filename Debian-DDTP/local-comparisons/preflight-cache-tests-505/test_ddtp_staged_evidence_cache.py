import sqlite3
import tempfile
import unittest
from pathlib import Path
import ddtp_submission_readiness as readiness


class StagedEvidenceCacheTests(unittest.TestCase):
    def test_database_revision_invalidates_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'queue.sqlite3'
            with sqlite3.connect(path) as db:
                db.execute('CREATE TABLE jobs(package,source,candidate,evidence,status)')
                db.execute("INSERT INTO jobs VALUES ('a','s','c','first','staged')")
            first = readiness._staged_evidence(path, readiness._file_stamp(path), None)
            self.assertEqual(first[('a','s','c')], 'first')
            with sqlite3.connect(path) as db:
                db.execute("UPDATE jobs SET evidence='updated evidence'")
            second = readiness._staged_evidence(path, readiness._file_stamp(path), None)
            self.assertEqual(second[('a','s','c')], 'updated evidence')

    def test_wal_revision_is_part_of_cache_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'queue.sqlite3'
            with sqlite3.connect(path) as db:
                db.execute('PRAGMA journal_mode=WAL')
                db.execute('CREATE TABLE jobs(package,source,candidate,evidence,status)')
                db.execute("INSERT INTO jobs VALUES ('a','s','c','first','staged')")
                db.commit()
                wal = Path(str(path)+'-wal')
                first = readiness._staged_evidence(path, readiness._file_stamp(path), readiness._file_stamp(wal))
                self.assertEqual(first[('a','s','c')], 'first')
                db.execute("UPDATE jobs SET evidence='second'")
                db.commit()
                second = readiness._staged_evidence(path, readiness._file_stamp(path), readiness._file_stamp(wal))
                self.assertEqual(second[('a','s','c')], 'second')


if __name__ == '__main__':
    unittest.main()
