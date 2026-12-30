import tempfile
import unittest
from pathlib import Path
from ddtp_package_flags import flag,blocked_revisions

class PackageFlagTests(unittest.TestCase):
    def test_cached_snapshot_is_immutable_and_refreshes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'flags.jsonl'
            flag('pkg','manual_hold','Check','source','old',path=p)
            snapshot=blocked_revisions(p)
            snapshot.clear()
            self.assertIn(('pkg','source','old'),blocked_revisions(p))
            flag('pkg','source_comparison_resolved','Checked','source','old',path=p)
            self.assertNotIn(('pkg','source','old'),blocked_revisions(p))
    def test_explicit_resolution_and_reflag(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'flags.jsonl'
            key=('pkg','source','candidate')
            flag('pkg','source_comparison','Review needed','source','candidate',path=p)
            self.assertIn(key,blocked_revisions(p))
            flag('pkg','source_comparison_resolved','Checked source','source','candidate',path=p)
            self.assertNotIn(key,blocked_revisions(p))
            flag('pkg','source_comparison','Review needed','source','candidate',path=p)
            self.assertIn(key,blocked_revisions(p))
            self.assertEqual(len(p.read_text().splitlines()),3)
    def test_other_revision_remains_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'flags.jsonl'
            flag('pkg','manual_hold','Check','source','old',path=p)
            flag('pkg','source_comparison_resolved','Checked','source','new',path=p)
            self.assertIn(('pkg','source','old'),blocked_revisions(p))
if __name__=='__main__':unittest.main()
