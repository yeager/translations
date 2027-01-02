import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from ddtp_build_debian_fallback import draft_revisions
from ddtp_used_revisions import used


class FallbackDraftCensusTests(unittest.TestCase):
    def test_inventory_is_not_a_draft_ledger(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            inventory = root / 'ddtss_full_queue_inventory.jsonl'
            inventory.write_text(json.dumps({
                'package': 'pending', 'source_short': 'Short', 'source_long': ' Long',
                'swedish_short': 'Kort', 'swedish_long': ' Lång', 'status': 'needs review'
            }) + '\n')
            draft = root / 'draft.json'
            draft.write_text(json.dumps([{
                'package': 'drafted', 'description_md5': 'draft-md5',
                'original_short': 'Short', 'original_long': ' Long'
            }]))
            index = draft_revisions([draft])
            pending_sha = hashlib.sha256(b'Short\n Long').hexdigest()
            self.assertFalse(used(index, 'pending', 'pending-md5', pending_sha))
            self.assertTrue(used(index, 'drafted', 'draft-md5', pending_sha))
            self.assertFalse(used(index, 'drafted', 'changed-md5', 'changed-source'))

    def test_no_drafts(self):
        self.assertEqual(draft_revisions([]), (set(), set(), set()))


if __name__ == '__main__':
    unittest.main()
