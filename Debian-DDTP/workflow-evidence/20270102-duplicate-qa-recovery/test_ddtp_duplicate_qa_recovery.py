import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_offline_review as offline
from ddtp_queue_correct_worker import candidate_sha


class DuplicateQARecoveryTests(unittest.TestCase):
    def test_only_collision_hold_is_requeued(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            a = dict(package='example', source_sha256='one', candidate_short='ett', candidate_long='text')
            b = dict(a, source_sha256='two', candidate_short='två')
            batch = root / 'batch.json'
            batch.write_text(json.dumps([a, b]))
            report = root / 'batch-alla-granskningar.json'
            report.write_text(json.dumps(dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                rows=[dict(package='example', source_sha256='two', candidate_sha256=candidate_sha(b))])))
            with patch.object(offline, 'SPOOL', root):
                db = offline.connect()
                for row, problem in ((a, None), (b, 'format error')):
                    db.execute('INSERT INTO jobs(package,source,candidate,release,item,status,evidence) '
                               'VALUES(?,?,?,?,?,?,?)', ('example', row['source_sha256'], candidate_sha(row),
                               'release', json.dumps(row), 'needs_check',
                               json.dumps(dict(qa_report=str(report), format_problem=problem))))
                db.commit()
                self.assertEqual(offline.recover_duplicate_qa(db), 1)
                self.assertEqual(dict(db.execute('SELECT source,status FROM jobs')),
                                 {'one': 'qa_pending', 'two': 'needs_check'})
                db.close()
