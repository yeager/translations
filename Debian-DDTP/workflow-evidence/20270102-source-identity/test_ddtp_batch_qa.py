import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ddtp_batch_qa import batch_checks, qa_row_ready
from ddtp_queue_correct_worker import candidate_sha


class BatchQATests(unittest.TestCase):
    def test_exact_row_and_batch_required(self):
        row = dict(package='example', source_sha256='source',
                   candidate_short='kort', candidate_long='lång')
        check = dict(package='example', source_sha256='source',
                     candidate_sha256=candidate_sha(row),
                     all_five_reports_current=True, lint_errors=[])
        self.assertTrue(qa_row_ready(row, check))
        self.assertFalse(qa_row_ready(row, dict(check, all_five_reports_current=False)))
        self.assertFalse(qa_row_ready(dict(row, candidate_long='ändrad'), check))
        with tempfile.TemporaryDirectory() as directory:
            batch = Path(directory) / 'batch.json'
            batch.write_text(json.dumps([row]))
            report = batch.with_name('batch-alla-granskningar.json')
            report.write_text(json.dumps(dict(batch_sha256=hashlib.sha256(
                batch.read_bytes()).hexdigest(), rows=[check])))
            self.assertTrue(qa_row_ready(row, batch_checks(batch)['example']))
            batch.write_text(json.dumps([row, row]))
            self.assertEqual(batch_checks(batch), {})
