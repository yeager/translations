import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_refresh_local_status import read_audit_counts


class AuditSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'audit.sqlite3'
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE audit (status TEXT)')
            db.execute('CREATE TABLE qa (revision TEXT)')
            db.execute("INSERT INTO audit VALUES ('language_review')")
            db.execute("INSERT INTO qa VALUES ('a')")

    def tearDown(self):
        self.temp.cleanup()

    def test_snapshot(self):
        self.assertEqual(read_audit_counts(self.path), ({'language_review': 1}, 1))

    def test_locked_database_recovers(self):
        locked = threading.Event()

        def hold_lock():
            with sqlite3.connect(self.path) as db:
                db.execute('BEGIN EXCLUSIVE')
                locked.set()
                time.sleep(0.15)

        worker = threading.Thread(target=hold_lock)
        worker.start()
        self.assertTrue(locked.wait(2))
        try:
            self.assertEqual(read_audit_counts(self.path, attempts=8, timeout=0.02, delay=0.01),
                             ({'language_review': 1}, 1))
        finally:
            worker.join()

    def test_other_errors_are_not_retried(self):
        with patch('ddtp_refresh_local_status.sqlite3.connect',
                   side_effect=sqlite3.OperationalError('no such table')) as connect:
            with self.assertRaises(sqlite3.OperationalError):
                read_audit_counts(self.path)
            self.assertEqual(connect.call_count, 1)


if __name__ == '__main__':
    unittest.main()
