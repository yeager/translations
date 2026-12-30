import io
from contextlib import nullcontext
import unittest
import urllib.error
from unittest.mock import patch
from ddtp_model_http import request_json, transient_model_error


class ModelHttpTests(unittest.TestCase):
    def setUp(self):
        slot = patch('ddtp_model_http.model_slot', side_effect=nullcontext)
        slot.start()
        self.addCleanup(slot.stop)

    @patch('ddtp_model_http.urllib.request.urlopen')
    def test_slow_local_inference_has_time_to_finish(self, open_url):
        open_url.return_value.__enter__.return_value = io.BytesIO(b'{"ok": true}')
        self.assertEqual(request_json('request'), {'ok': True})
        open_url.assert_called_once_with('request', timeout=600)

    def test_transient_errors_are_distinguished_from_bad_output(self):
        self.assertTrue(transient_model_error('HTTP Error 503: Service Unavailable'))
        self.assertFalse(transient_model_error('incomplete segment coverage'))

    @patch('ddtp_model_http.time.sleep')
    @patch('ddtp_model_http.urllib.request.urlopen')
    def test_transient_503_retries(self, open_url, sleep):
        open_url.side_effect = [
            urllib.error.HTTPError('http://localhost', 503, 'unavailable', {}, None),
            io.BytesIO(b'{"ok": true}')]
        self.assertEqual(request_json('request'), {'ok': True})
        sleep.assert_called_once_with(2)

    @patch('ddtp_model_http.urllib.request.urlopen')
    def test_bad_request_not_retried(self, open_url):
        open_url.side_effect = urllib.error.HTTPError('http://localhost', 400, 'bad', {}, None)
        with self.assertRaises(urllib.error.HTTPError):
            request_json('request')
        self.assertEqual(open_url.call_count, 1)


if __name__ == '__main__':
    unittest.main()
