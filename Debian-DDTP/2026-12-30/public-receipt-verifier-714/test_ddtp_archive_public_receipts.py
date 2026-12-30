import json
import tempfile
import unittest
from pathlib import Path
from ddtp_verify_public import archive_saved_keys

class ArchiveReceiptTests(unittest.TestCase):
    def test_only_exact_verified_saves_are_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'journal.jsonl'
            base=dict(package='test',description_id=12,source_sha256='src',candidate_sha256='sv')
            rows=[dict(base,status='attempt_started'),dict(base,status='saved_verified'),
                  dict(base,status='already_published',description_id=13),
                  dict(base,status='saved_verified',description_id=None)]
            path.write_text('\n'.join(map(json.dumps,rows))+'\ninvalid\n')
            self.assertEqual(archive_saved_keys(path),{('test','12','src','sv')})
            self.assertNotIn(('test','12','src','different'),archive_saved_keys(path))

if __name__=='__main__': unittest.main()
