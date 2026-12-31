import subprocess
import unittest
from unittest.mock import patch
import ddtp_sync_translation_memory as sync


class PushRetryTests(unittest.TestCase):
    def test_remote_advance_rebases_and_retries(self):
        calls = []
        refs = iter(('old', 'new'))
        def git(*args):
            calls.append(args)
            if args[0] == 'push' and sum(c[0] == 'push' for c in calls) == 1:
                raise subprocess.CalledProcessError(1, args)
            if args[0] == 'rev-parse':
                return next(refs)
            return ''
        with patch.object(sync, 'git', git):
            sync.push_with_rebase()
        self.assertIn(('rebase', 'origin/main'), calls)
        self.assertEqual(sum(c[0] == 'push' for c in calls), 2)

    def test_rebase_conflict_aborts(self):
        calls = []
        refs = iter(('old', 'new'))
        def git(*args):
            calls.append(args)
            if args[0] == 'push' or args == ('rebase', 'origin/main'):
                raise subprocess.CalledProcessError(1, args)
            if args[0] == 'rev-parse':
                return next(refs)
            return ''
        with patch.object(sync, 'git', git), self.assertRaises(subprocess.CalledProcessError):
            sync.push_with_rebase()
        self.assertIn(('rebase', '--abort'), calls)


if __name__ == '__main__':
    unittest.main()
