import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from ddtp_local_comparison_tmx import digest, model_review_rows, exclude_rejected_agent_units
from ddtp_legacy_model_review import checked_result
from ddtp_queue_correct_worker import sha, candidate_sha


class ModelMemoryTests(unittest.TestCase):
    def fixture(self, root, verdict):
        row = dict(package='example', original_short='A library',
                   original_long='A useful library.', candidate_short='Ett bibliotek',
                   candidate_long='Ett användbart bibliotek.')
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        batch = root / 'DDTP-legacy-independent-099.json'
        batch.write_text(json.dumps([row]))
        qa = root / (batch.stem + '-alla-granskningar.json')
        qa.write_text('{}')
        finding = checked_result(row, [
            dict(verdict=verdict, reason='Library / bibliotek terminology'),
            dict(verdict=verdict, reason='Useful / användbart adjective')])
        report = root / 'model-local-legacy-099.json'
        report.write_text(json.dumps(dict(reviewer_kind='local_model', model='qwen3-local',
            independent_account_review=False, batch=batch.name, batch_sha256=digest(batch),
            qa_sha256=digest(qa), rows=[finding])))
        return row, batch, report

    def test_flagged_pairs_removed_even_without_current_linter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row, _, _ = self.fixture(root, 'incorrect')
            self.assertEqual(len(list(model_review_rows(root))), 1)
            tmx = root / 'test.tmx'
            tmx.write_text('<tmx><body><tu><tuv xml:lang="en"><seg>A library</seg></tuv>'
                           '<tuv xml:lang="sv"><seg>Ett bibliotek</seg></tuv></tu>'
                           '<tu><tuv xml:lang="en"><seg>Other</seg></tuv>'
                           '<tuv xml:lang="sv"><seg>Annat</seg></tuv></tu></body></tmx>')
            self.assertEqual(exclude_rejected_agent_units(tmx, root), 1)
            self.assertEqual(len(ET.parse(tmx).findall('.//tu')), 1)

    def test_changed_batch_cannot_supply_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, batch, _ = self.fixture(root, 'equivalent')
            batch.write_text('[]')
            self.assertEqual(list(model_review_rows(root)), [])

    def test_positive_requires_current_report_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, _, report = self.fixture(root, 'equivalent')
            with patch('ddtp_legacy_model_review.validate_report', side_effect=ValueError('stale')):
                self.assertEqual(list(model_review_rows(root, current=True)), [])
            self.assertEqual(len(list(model_review_rows(root))), 1)


if __name__ == '__main__':
    unittest.main()
