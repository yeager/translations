import json
import tempfile
import unittest
from pathlib import Path
from ddtp_local_translate import REVISION, digest, retryable_token_failure
from ddtp_offline_draft_producer import pending


class OutputLimitRetryTest(unittest.TestCase):
    def test_only_first_output_limit_failure_retries(self):
        failure = dict(status='needs_check', reason='output reached token limit')
        self.assertTrue(retryable_token_failure(failure))
        self.assertFalse(retryable_token_failure(dict(failure, smaller_chunk_retry=True)))
        self.assertFalse(retryable_token_failure(dict(failure, status='draft')))
        self.assertFalse(retryable_token_failure(dict(status='needs_check', reason='other error')))

    def test_pending_matches_exact_input_and_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_paragraphs=['Long'])
            record = dict(package='example', input_sha256=digest(['Short', 'Long']),
                          model_revision=REVISION, status='needs_check',
                          reason='output reached token limit')
            ref = root / 'ref.jsonl'
            ref.write_text(json.dumps(record)+'\n')
            for n, expected in [('001', True), ('080', True), ('081', True), ('088', True)]:
                batch = root / f'DDTP-debian-fallback-{n}-utkast.json'
                batch.write_text(json.dumps([row]))
                self.assertEqual(pending(batch, ref), expected)
            ref.write_text(json.dumps(dict(record, smaller_chunk_retry=True))+'\n')
            self.assertFalse(pending(batch, ref))


if __name__ == '__main__':
    unittest.main()
