import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_sync_translation_memory import independently_compared_units


class IndependentMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        folder = self.root / '.ddtp-offline-review'
        folder.mkdir()
        row = dict(package='example', original_short='Short', original_long='Long',
                   candidate_short='Kort', candidate_long='Lång')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        key = dict(package='example', source_sha256=row['source_sha256'],
                   candidate_sha256=candidate_sha(row))
        batch = folder / 'batch-test.json'
        batch.write_text(json.dumps([row]))
        qa = dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                  rows=[dict(**key, all_five_reports_current=True, lint_errors=0,
                      tools_current={t: True for t in ('svlang', 'hunspell-sv', 'swedish-tm',
                                       'l10n-lint', 'swedish-foss-terminology')})])
        self.qa = folder / 'batch-test-alla-granskningar.json'
        self.qa.write_text(json.dumps(qa))
        report = dict(batch=batch.name, batch_sha256=qa['batch_sha256'],
                      qa_sha256=hashlib.sha256(self.qa.read_bytes()).hexdigest(),
                      signed_source_verified=True,
                      rows=[dict(**key, finding='semantically_equivalent', note='Compared')])
        self.report = self.root / 'DDTP-nonqt-independent-review-test.json'
        self.report.write_text(json.dumps(report))

    @patch('ddtp_semantic_hold.semantic_hold', return_value=None)
    def test_exact_review_exported(self, _hold):
        self.assertEqual(list(independently_compared_units(self.root)),
                         [('example', 'Short', 'Kort'), ('example', 'Long', 'Lång')])

    def test_changed_qa_rejected(self):
        self.qa.write_text(self.qa.read_text() + ' ')
        self.assertEqual(list(independently_compared_units(self.root)), [])

    @patch('ddtp_semantic_hold.semantic_hold', return_value='Held')
    def test_held_revision_rejected(self, _hold):
        self.assertEqual(list(independently_compared_units(self.root)), [])


if __name__ == '__main__':
    unittest.main()
