import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import ddtp_malin_model_worker as worker

class MalinPackageLockTest(unittest.TestCase):
    def test_bulk_selection_skips_busy_package(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(worker,'ROOT',Path(directory)):
            with worker.package_review_lock('first'):
                jobs=[(1,'first',{}),(2,'second',{})]
                self.assertEqual(worker.select_available(jobs,1),[jobs[1]])
                self.assertEqual(worker.select_available(jobs,1,targeted=True),[jobs[0]])

    def test_only_same_package_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(worker,'ROOT',Path(directory)):
            with worker.package_review_lock('one') as first:
                self.assertTrue(first)
                with worker.package_review_lock('one') as duplicate:
                    self.assertFalse(duplicate)
                with worker.package_review_lock('two') as other:
                    self.assertTrue(other)
            with worker.package_review_lock('one') as released:
                self.assertTrue(released)

if __name__=='__main__': unittest.main()
