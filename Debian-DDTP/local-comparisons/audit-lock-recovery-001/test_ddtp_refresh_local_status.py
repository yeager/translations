import sqlite3
import json
from contextlib import closing
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_refresh_local_status import read_audit_counts, audit_snapshot


class AuditSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'audit.sqlite3'
        with closing(sqlite3.connect(self.path)) as db, db:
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
            with closing(sqlite3.connect(self.path)) as db, db:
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

    def test_locked_snapshot_preserves_counts_and_marks_stale(self):
        root = Path(self.temp.name)
        (root / 'DDTP-lokal-status.json').write_text(json.dumps({
            'audit_status': {'language_review': 7}, 'five_tool_qa_rows': 12,
            'audit_freshness': {'checked_at': 'previous'}}))
        with patch('ddtp_refresh_local_status.read_audit_counts',
                   side_effect=sqlite3.OperationalError('database is locked')):
            audit, qa, freshness = audit_snapshot(root)
        self.assertEqual((audit, qa), ({'language_review': 7}, 12))
        self.assertEqual(freshness['state'], 'stale_database_locked')
        self.assertEqual(freshness['checked_at'], 'previous')

    def test_missing_snapshot_is_not_reported_as_zero(self):
        with patch('ddtp_refresh_local_status.read_audit_counts',
                   side_effect=sqlite3.OperationalError('database is locked')):
            audit, qa, freshness = audit_snapshot(Path(self.temp.name))
        self.assertIsNone(audit)
        self.assertIsNone(qa)
        self.assertEqual(freshness['state'], 'stale_database_locked')


if __name__ == '__main__':
    unittest.main()
