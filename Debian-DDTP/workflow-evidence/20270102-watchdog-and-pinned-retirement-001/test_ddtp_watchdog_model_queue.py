import sqlite3
import tempfile
import unittest
from pathlib import Path

from ddtp_watchdog import model_queue_health


class ModelQueueTests(unittest.TestCase):
    def test_tracks_grants_without_modifying_database(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'queue.sqlite3'
            with sqlite3.connect(path) as db:
                db.execute('CREATE TABLE tickets(seq INTEGER, token TEXT, background INTEGER, granted INTEGER)')
                db.executemany('INSERT INTO tickets VALUES (?,?,?,?)',
                               [(1, 'a', 0, 1), (2, 'b', 0, 0), (3, 'c', 1, 0)])
            report, state = model_queue_health({}, 100, path)
            self.assertEqual(report['waiting_foreground'], 1)
            self.assertEqual(report['waiting_background'], 1)
            self.assertEqual(report['state'], 'ok')
            self.assertEqual(model_queue_health(state, 1000, path)[0]['state'], 'long_grant')
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute('SELECT count(*) FROM tickets').fetchone()[0], 3)
                db.execute("UPDATE tickets SET token='new' WHERE token='a'")
            self.assertEqual(model_queue_health(state, 1000, path)[0]['state'], 'ok')

    def test_missing_queue_is_not_created(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'missing'
            self.assertEqual(model_queue_health({}, 100, path)[0]['state'], 'unavailable')
            self.assertFalse(path.exists())
