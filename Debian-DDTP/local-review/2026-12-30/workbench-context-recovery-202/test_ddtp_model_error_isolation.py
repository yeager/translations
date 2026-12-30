import unittest
from unittest.mock import patch

import ddtp_workbench_semantic_stage as stage
from ddtp_model_http import transient_model_error


class ModelErrorIsolationTests(unittest.TestCase):
    def test_timeouts_are_retryable(self):
        for message in ('timed out', 'Local model inference queue busy', 'HTTP Error 503'):
            self.assertTrue(transient_model_error(message))
        self.assertFalse(transient_model_error('incomplete segment coverage'))

    def test_invalid_row_does_not_discard_other_comparisons(self):
        rows = [dict(package=p, source_sha256='src') for p in ('good', 'bad')]
        def compare(group):
            if any(key[1] == 'bad' and key[0] == 'malin' for _, key, _ in group):
                raise ValueError('incomplete segment coverage')
            return {key: [dict(verdict='equivalent')] for _, key, _ in group}
        with patch.object(stage, 'candidate_sha', return_value='candidate'), \
             patch.object(stage, 'comparison_groups', side_effect=lambda rows: [rows] if rows else []), \
             patch('ddtp_model_account_review.compare_group', side_effect=compare):
            results = stage.compare_draft_group([(row, 'test') for row in rows])
        self.assertEqual(results[0]['status'], 'compared')
        self.assertEqual(results[1]['status'], 'error')
        self.assertIn('first', results[1])
        self.assertNotIn('second', results[1])


if __name__ == '__main__':
    unittest.main()
