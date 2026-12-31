import unittest
from types import SimpleNamespace
from ddtp_ordered_review_cycle import run_cycle


class ReviewCycleTests(unittest.TestCase):
    def test_drains_before_and_after_comparison(self):
        calls = []
        def run(command, **kwargs):
            calls.append(command[command.index('--phase') + 1])
            return SimpleNamespace(returncode=0)
        self.assertEqual(run_cycle('axel', run=run), 0)
        self.assertEqual(calls, ['apply', 'compare', 'apply'])

    def test_failure_stops_cycle(self):
        calls = []
        def run(command, **kwargs):
            calls.append(command)
            return SimpleNamespace(returncode=1)
        self.assertEqual(run_cycle('alma', run=run), 1)
        self.assertEqual(len(calls), 1)


if __name__ == '__main__':
    unittest.main()
