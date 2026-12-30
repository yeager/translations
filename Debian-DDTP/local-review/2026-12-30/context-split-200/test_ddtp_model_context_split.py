import io
import unittest
import urllib.error
from unittest.mock import patch

from ddtp_model_http import ModelContextExceeded, request_json
from ddtp_model_account_review import compare_group_resilient


class ContextSplitTests(unittest.TestCase):
    def test_splits_and_retains_other_results(self):
        group = [(i, str(i), {}) for i in range(4)]
        def compare(items):
            if len(items) > 1 or items[0][1] == '1':
                raise ModelContextExceeded('too long')
            return {items[0][1]: ['equivalent']}
        with patch('ddtp_model_account_review.compare_group', side_effect=compare):
            results, errors = compare_group_resilient(group)
        self.assertEqual(set(results), {'0', '2', '3'})
        self.assertEqual(set(errors), {'1'})

    def test_http_context_error_is_identified(self):
        error = urllib.error.HTTPError('http://localhost', 400, 'Bad Request', {},
            io.BytesIO(b'request exceeds the available context size'))
        with patch('ddtp_model_http.model_slot') as slot, patch(
                'ddtp_model_http.urllib.request.urlopen', side_effect=error):
            slot.return_value.__enter__.return_value = None
            with self.assertRaises(ModelContextExceeded):
                request_json('http://localhost')

    def test_network_failure_propagates(self):
        with patch('ddtp_model_account_review.compare_group', side_effect=TimeoutError()):
            with self.assertRaises(TimeoutError):
                compare_group_resilient([(0, 'a', {})])


if __name__ == '__main__':
    unittest.main()
