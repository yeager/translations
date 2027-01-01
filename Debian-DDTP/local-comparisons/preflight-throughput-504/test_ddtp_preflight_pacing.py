import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import ddtp_popcon_preflight as preflight

class PacingTests(unittest.TestCase):
    @patch.object(preflight.time, 'sleep')
    @patch.object(preflight, '_original_get')
    def test_retry_after_throttling(self, get, sleep):
        get.side_effect = [HTTPError('https://example.invalid', 429, 'rate limited',
                                     {'Retry-After': '12'}, None), 'ok']
        self.assertEqual(preflight.paced_get('https://example.invalid'), 'ok')
        self.assertIn(unittest.mock.call(12), sleep.call_args_list)

    @patch.object(preflight.time, 'sleep')
    @patch.object(preflight, '_original_get')
    def test_non_retryable_error(self, get, sleep):
        get.side_effect = HTTPError('https://example.invalid', 404, 'missing', {}, None)
        with self.assertRaises(HTTPError):
            preflight.paced_get('https://example.invalid')
        self.assertEqual(get.call_count, 1)

if __name__ == '__main__':
    unittest.main()
