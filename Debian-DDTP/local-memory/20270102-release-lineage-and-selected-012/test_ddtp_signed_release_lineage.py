import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_signed_release_lineage import pinned_predecessor
from ddtp_signed_correction_queue import saved_revision_matches


class ReleaseLineageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.release = 'a' * 64
        self.name = 'DDTP-signed-qa-inventory-024.json'
        self.old = dict(package='example', description_md5='b' * 32,
            original_short='Library', original_long=' English text',
            candidate_short='Bibliotek', candidate_long=' Svensk text',
            release_sha256=self.release, source_sha256=sha('Library', ' English text'))
        self.path = self.root / '.ddtp-signed-qa' / self.release / self.name
        self.path.parent.mkdir(parents=True)
        self.path.write_text(json.dumps([self.old]))
        self.row = dict(self.old, signed_inventory=self.name,
            signed_inventory_sha256=hashlib.sha256(self.path.read_bytes()).hexdigest(),
            signed_previous_sha256=candidate_sha(self.old),
            candidate_short='Nytt bibliotek')
        self.current = {self.old['description_md5']: dict(self.old)}

    def test_unchanged_pair_after_rollover(self):
        self.assertEqual(pinned_predecessor(self.row, self.root, self.current), self.old)

    def test_changed_current_translation_or_source_rejected(self):
        current = self.current[self.old['description_md5']]
        for field in ('candidate_long', 'original_long', 'package'):
            original = current[field]
            current[field] = 'Changed'
            with self.assertRaises(ValueError):
                pinned_predecessor(self.row, self.root, self.current)
            current[field] = original

    def test_tampered_inventory_rejected(self):
        self.path.write_text('[]')
        with self.assertRaises(ValueError):
            pinned_predecessor(self.row, self.root, self.current)

    def test_path_traversal_rejected(self):
        self.row['signed_inventory'] = '../other.json'
        with self.assertRaises(ValueError):
            pinned_predecessor(self.row, self.root, self.current)

    def test_duplicate_inventory_entry_rejected(self):
        self.path.write_text(json.dumps([self.old, self.old]))
        self.row['signed_inventory_sha256'] = hashlib.sha256(self.path.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):
            pinned_predecessor(self.row, self.root, self.current)

    def test_only_exact_verified_save_is_reconciled(self):
        receipt = dict(status='saved_verified', description_id=123,
                       source_sha256=self.row['source_sha256'],
                       candidate_sha256=candidate_sha(self.row))
        self.assertTrue(saved_revision_matches(self.row, {'example': receipt}))
        for field in ('status', 'description_id', 'source_sha256', 'candidate_sha256'):
            changed = dict(receipt, **{field: None})
            self.assertFalse(saved_revision_matches(self.row, {'example': changed}))
