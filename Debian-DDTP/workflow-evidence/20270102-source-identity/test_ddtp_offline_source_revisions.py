import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_offline_review as offline


class SourceRevisionTest(unittest.TestCase):
    def test_changed_sources_are_not_suppressed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(offline, 'SPOOL', root):
                db = offline.connect()
            db.execute("INSERT INTO jobs(package,source,candidate,release,item,status) "
                       "VALUES('example','old','candidate','release','{}','staged')")
            db.commit()
            batch = root / 'batch.json'
            batch.write_text(json.dumps([dict(package='other', source_sha256='archived')]))
            with patch.object(offline, 'archive_batches', return_value=[batch]):
                used = offline.used_revisions(db, 'release')
            self.assertIn(('example', 'old'), used)
            self.assertIn(('other', 'archived'), used)
            self.assertNotIn(('example', 'new'), used)
            db.close()


if __name__ == '__main__':
    unittest.main()
