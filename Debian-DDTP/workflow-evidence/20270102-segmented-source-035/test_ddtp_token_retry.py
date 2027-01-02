import unittest
from ddtp_local_translate import retryable_token_failure

class TokenRetryTest(unittest.TestCase):
    def test_limit_failures_only(self):
        self.assertTrue(retryable_token_failure(dict(status='needs_check', reason='input exceeds 384 tokens')))
        self.assertTrue(retryable_token_failure(dict(status='needs_check', reason='output reached token limit')))
        self.assertFalse(retryable_token_failure(dict(status='needs_check', reason='output reached token limit', smaller_chunk_retry=True)))
        self.assertFalse(retryable_token_failure(dict(status='needs_check', reason='requires scope review')))
        self.assertFalse(retryable_token_failure(dict(status='draft')))

if __name__ == '__main__':
    unittest.main()
