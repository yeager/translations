import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_model_account_review as review


class IncrementalComparisonsTest(unittest.TestCase):
    def test_completed_group_survives_later_failure(self):
        key = ('malin', 'example', 'source', 'candidate')
        groups = [[(1, key, {})], [(2, ('axel', 'other', 's', 'c'), {})]]
        with tempfile.TemporaryDirectory() as directory:
            evidence = Path(directory) / 'evidence.jsonl'
            log = Path(directory) / 'results.jsonl'
            with patch.object(review, 'EVIDENCE', evidence), \
                 patch.object(review, 'blocked_revisions', return_value=set()), \
                 patch.object(review, 'compare_group', side_effect=[
                     {key: [{'verdict': 'equivalent', 'reason': 'Matched.'}]},
                     RuntimeError('interrupted')]):
                with self.assertRaises(RuntimeError):
                    review.process_groups(groups, log)
            self.assertEqual(json.loads(evidence.read_text())['package'], 'example')
            self.assertEqual(json.loads(log.read_text())['status'], 'passed')


if __name__ == '__main__':
    unittest.main()
