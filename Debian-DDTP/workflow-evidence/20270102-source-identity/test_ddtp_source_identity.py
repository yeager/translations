import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_offline_review as offline
from ddtp_source_identity import source_identity


class SourceIdentityTests(unittest.TestCase):
    def test_wrapping_and_indent_do_not_duplicate_same_description(self):
        old = dict(package='example', description_md5='abc',
                   original_short='Short', original_long='A long\n description.\n .\n Next.')
        new = dict(old, original_long=' A long description.\n .\n Next.')
        self.assertEqual(source_identity(old), source_identity(new))
        self.assertNotEqual(source_identity(old), source_identity(dict(new, description_md5='def')))
        self.assertNotEqual(source_identity(old), source_identity(dict(new, original_long=' A different description.')))

    def test_archive_identity_is_used_alongside_original_hash(self):
        row = dict(package='example', description_md5='abc', source_sha256='old',
                   original_short='Short', original_long='Text.')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(offline, 'SPOOL', root):
                db = offline.connect()
            batch = root / 'batch.json'
            batch.write_text(json.dumps([row]))
            with patch.object(offline, 'archive_batches', return_value=[batch]):
                used = offline.used_revisions(db, 'release')
            self.assertIn(('example', 'old'), used)
            self.assertIn(('example', source_identity(row)), used)
            db.close()
