import json
from pathlib import Path
import shutil
import tempfile
import unittest

from ddtp_verify_offline_signed_580 import verify, digest
from ddtp_build_debian_fallback import INDEX
from ddtp_signed_published_sources import signed_pairs
from ddtp_promote_signed_staging import current_revision

STAGE = Path(__file__).resolve().parent / '.ddtp-signed-qa/staged-580'


class OfflineSigned580Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pairs = signed_pairs()
        cls.release = digest((INDEX / 'InRelease').read_bytes())
        cls.linter = current_revision()

    def test_exact_local_evidence(self):
        self.assertEqual(verify(STAGE, self.pairs, self.release, self.linter)['package'], 'docker.io')

    def test_changed_release_is_held(self):
        with self.assertRaises(ValueError):
            verify(STAGE, self.pairs, 'stale', self.linter)

    def test_changed_linter_is_held(self):
        with self.assertRaises(ValueError):
            verify(STAGE, self.pairs, self.release, 'stale')

    def test_role_and_hash_are_required(self):
        for filename, field in (
            ('offline-review-signed-580.json', 'reviewer'),
            ('malin-author-comparison-580.json', 'qa_sha256'),
            ('DDTP-signed-qa-fixes-580-alla-granskningar.json', 'batch_sha256'),
        ):
            with self.subTest(filename=filename), tempfile.TemporaryDirectory() as tmp:
                stage = Path(tmp) / 'staged-580'
                shutil.copytree(STAGE, stage)
                path = stage / filename
                obj = json.loads(path.read_text())
                obj[field] = 'changed'
                path.write_text(json.dumps(obj))
                with self.assertRaises(ValueError):
                    verify(stage, self.pairs, self.release, self.linter)


if __name__ == '__main__':
    unittest.main()
