import unittest
from unittest.mock import Mock, patch
from ddtp_send_parallel import FetchUnavailable, submit_new
from ddtp_network_backoff import transport_error


class FetchUnavailableTests(unittest.TestCase):
    def test_fetch_503_never_posts_translation(self):
        client = Mock()
        client._request.return_value = (200, "no form")
        entry = dict(package="example", original_short="example", original_long="text")
        with patch("ddtp_send_parallel.paced_write", return_value=(503, "unavailable")) as write:
            with self.assertRaises(FetchUnavailable) as failure:
                submit_new(client, entry, 42)
        self.assertEqual(write.call_count, 1)
        self.assertIn("/fetch?", write.call_args.args[1])
        self.assertTrue(transport_error(failure.exception))


if __name__ == "__main__":
    unittest.main()
