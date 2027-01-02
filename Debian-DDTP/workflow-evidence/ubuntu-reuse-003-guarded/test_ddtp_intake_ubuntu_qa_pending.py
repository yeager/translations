import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_intake_ubuntu_qa_pending as intake


class UbuntuIntakeTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.batch = Path(self.temp.name) / 'batch.json'
        self.report = Path(self.temp.name) / 'report.json'
        self.row = dict(package='example', original_short='example', original_long=' source',
                        candidate_short='Exempel', candidate_long=' text')
        self.row['source_sha256'] = intake.sha('example', ' source')

    def write(self, warning=False, duplicate=False):
        rows = [self.row, self.row] if duplicate else [self.row]
        self.batch.write_text(json.dumps(rows))
        check = dict(package='example', source_sha256=self.row['source_sha256'],
                     candidate_sha256=intake.candidate_sha(self.row),
                     all_five_reports_current=True, lint_errors=[],
                     lint_warnings=['warning'] if warning else [])
        self.report.write_text(json.dumps(dict(
            batch_sha256=hashlib.sha256(self.batch.read_bytes()).hexdigest(), rows=[check])))

    def test_stale_batch_is_rejected(self):
        self.write()
        self.batch.write_text('[]')
        with self.assertRaisesRegex(ValueError, 'Stale QA'):
            intake.candidates(self.batch, self.report)

    def test_warnings_do_not_enter_semantic_queue(self):
        self.write(warning=True)
        rows, reasons = intake.candidates(self.batch, self.report)
        self.assertEqual(rows, [])
        self.assertEqual(reasons['qa_or_hash'], 1)

    def test_duplicate_packages_rejected(self):
        self.write(duplicate=True)
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            intake.candidates(self.batch, self.report)

    def test_missing_coverage_rejected(self):
        self.write()
        report = json.loads(self.report.read_text())
        report['rows'] = []
        self.report.write_text(json.dumps(report))
        with self.assertRaisesRegex(ValueError, 'Incomplete QA'):
            intake.candidates(self.batch, self.report)


if __name__ == '__main__':
    unittest.main()
