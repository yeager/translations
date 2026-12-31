import json
import sqlite3
import unittest
from unittest.mock import patch

from ddtp_offline_chunks import chunks, step


class ChunkTests(unittest.TestCase):
    def setUp(self):
        self.item = dict(original_short='Short', candidate_short='Kort',
                         original_long='A' * 1800 + '\n .\n' + 'B' * 1800,
                         candidate_long='C' * 1800 + '\n .\n' + 'D' * 1800)
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package,source,candidate,status,evidence,retry)')
        self.db.execute("INSERT INTO jobs VALUES('p','s','c','model_pending',NULL,0)")
        self.row = ('p', 's', 'c', self.item)

    def test_resume_and_require_both_passes(self):
        def compare(pairs, label, labels):
            return [dict(index=i, verdict='equivalent', reason=label) for i in range(len(pairs))]
        self.assertEqual(len(chunks(self.item)), 3)
        with patch('ddtp_offline_chunks.compare_segments', side_effect=compare) as mock:
            for _ in range(6):
                self.assertEqual(step(self.db, self.row), 'chunk_saved')
            self.assertEqual(step(self.db, self.row), 'compared')
            self.assertEqual(mock.call_count, 6)
        status, evidence = self.db.execute('SELECT status,evidence FROM jobs').fetchone()
        self.assertEqual(status, 'local_compared')
        self.assertEqual(len(json.loads(evidence)['second']), 3)

    def test_uncertain_never_promoted(self):
        with patch('ddtp_offline_chunks.compare_segments', return_value=[
            dict(index=0, verdict='uncertain', reason='ambiguous')]):
            self.assertEqual(step(self.db, self.row), 'needs_check')
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0], 'needs_check')


if __name__ == '__main__':
    unittest.main()
