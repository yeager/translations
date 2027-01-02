import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_signed_qa_worker import plan_batches
from ddtp_alla_granskningar import lint_report_current


class SignedPlanningTests(unittest.TestCase):
    def test_lint_revision_change_requires_refresh(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / 'lint.json'
            report.write_text(json.dumps(dict(batch_sha256='batch', linter_revision='old', issues=[])))
            with patch('ddtp_alla_granskningar.subprocess.check_output', return_value='new\n'):
                self.assertFalse(lint_report_current(report, 'batch'))
            with patch('ddtp_alla_granskningar.subprocess.check_output', return_value='old\n'):
                self.assertTrue(lint_report_current(report, 'batch'))
                self.assertFalse(lint_report_current(report, 'changed'))

    def test_completed_batches_preserved_and_pending_ranked(self):
        rows = [dict(package=f'pkg{i:03}', description_md5=f'{i:032x}',
                     source_sha256=str(i), candidate_short='kort', candidate_long='lång')
                for i in range(205)]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / ('a' * 64)
            folder.mkdir()
            paths = plan_batches(rows, folder, {})
            frozen = paths[0].read_bytes()
            paths[0].with_name(paths[0].stem+'-alla-granskningar.json').write_text(json.dumps(
                dict(batch_sha256=hashlib.sha256(frozen).hexdigest(), total=100)))
            ranks = {'pkg204': 1, 'pkg150': 2}
            paths = plan_batches(rows, folder, ranks)
            self.assertEqual(paths[0].read_bytes(), frozen)
            pending = json.loads(paths[1].read_text())
            self.assertEqual([r['package'] for r in pending[:2]], ['pkg204', 'pkg150'])
            ids = [r['description_md5'] for p in paths for r in json.loads(p.read_text())]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertEqual(len(ids), len(rows))


if __name__ == '__main__':
    unittest.main()
