import unittest
from types import SimpleNamespace
from unittest.mock import patch

import ddtp_publish_reviewed_batches as archive


class ArchiveCleanRetryTest(unittest.TestCase):
    def test_transient_dirty_checkout_is_rechecked_without_modification(self):
        calls = []

        def git(*args, **kwargs):
            calls.append(args)
            output = ""
            if args[0] == "branch":
                output = "main"
            elif args[0] == "status" and sum(c[0] == "status" for c in calls) < 3:
                output = " M other-work"
            return SimpleNamespace(stdout=output)

        with patch.object(archive, "git", side_effect=git), patch.object(archive.time, "sleep") as sleep:
            archive.sync_archive()
        self.assertEqual(sleep.call_count, 2)
        self.assertFalse(any(c[0] in ("reset", "clean", "checkout") for c in calls))

    def test_persistent_changes_are_preserved(self):
        def git(*args, **kwargs):
            return SimpleNamespace(stdout="main" if args[0] == "branch" else " M other-work")

        with patch.object(archive, "git", side_effect=git), patch.object(archive.time, "sleep"):
            with self.assertRaisesRegex(RuntimeError, "uncommitted changes"):
                archive.sync_archive()
