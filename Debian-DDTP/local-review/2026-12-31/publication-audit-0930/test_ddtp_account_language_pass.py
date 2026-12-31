import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_account_language_pass import account_pass, load_passes
from ddtp_model_account_review import compare, segments


class AccountPassTests(unittest.TestCase):
    def setUp(self):
        self.item = dict(package='example', source_sha256='src', original_short='Library',
                         original_long='First paragraph.\n .\nSecond paragraph.',
                         candidate_short='Bibliotek', candidate_long='Första stycket.\n .\nAndra stycket.')
        self.row = dict(account='axel', package='example', source_sha256='src', candidate_sha256='sv',
                        method='local_model_source_comparison', model='qwen3-local', status='passed',
                        compared_at=10, note='Local model comparison',
                        segments=[dict(index=i, verdict='equivalent', reason='Compared') for i in range(3)])

    def test_exact_revision_and_complete_segments_required(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'passes.jsonl'
            path.write_text(json.dumps(self.row)+'\n')
            passes = load_passes(path)
            self.assertIsNotNone(account_pass(passes, 'axel', self.item, 'sv', before=11))
            self.assertIsNone(account_pass(passes, 'alma', self.item, 'sv'))
            self.assertIsNone(account_pass(passes, 'axel', self.item, 'other'))
            self.assertIsNone(account_pass(passes, 'axel', self.item, 'sv', before=9))
            self.row['segments'].pop()
            path.write_text(json.dumps(self.row)+'\n')
            self.assertIsNone(account_pass(load_passes(path), 'axel', self.item, 'sv'))

    def test_uncertain_model_result_is_not_a_pass(self):
        self.row['segments'][0]['verdict'] = 'uncertain'
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'passes.jsonl'
            path.write_text(json.dumps(self.row)+'\n')
            self.assertFalse(load_passes(path))

    def test_segment_count_mismatch_fails(self):
        self.item['candidate_long'] = 'Bara ett stycke.'
        with self.assertRaises(ValueError):
            segments(self.item)

    def test_incomplete_model_response_rejected(self):
        payload = dict(choices=[dict(finish_reason='length', message=dict(content='{}'))])
        with patch('ddtp_model_account_review.request_json', return_value=payload):
            with self.assertRaises(ValueError):
                compare(self.item, 'axel')


if __name__ == '__main__':
    unittest.main()
