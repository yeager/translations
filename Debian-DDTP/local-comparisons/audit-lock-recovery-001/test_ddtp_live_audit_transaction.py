import sqlite3
import unittest

from ddtp_live_queue_audit import save_audit


class AuditTransactionTests(unittest.TestCase):
    def test_failed_cleanup_rolls_back_insert(self):
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.execute('CREATE TABLE audit (package, checked, revision, status, data)')
        with self.assertRaises(sqlite3.OperationalError):
            save_audit(db, 'example', 1, 'revision', 'language_review', '{}')
        self.assertFalse(db.in_transaction)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM audit').fetchone()[0], 0)

    def test_success_commits_and_clears_failure(self):
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.execute('CREATE TABLE audit (package PRIMARY KEY, checked, revision, status, data)')
        db.execute('CREATE TABLE failures (package, retry)')
        db.execute("INSERT INTO failures VALUES ('example', 1)")
        db.commit()
        save_audit(db, 'example', 2, 'revision', 'language_review', '{}')
        self.assertFalse(db.in_transaction)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM audit').fetchone()[0], 1)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM failures').fetchone()[0], 0)
