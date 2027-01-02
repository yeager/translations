import json
import tempfile
import unittest
from pathlib import Path

from ddtp_exact_comparison_reuse import (exact_comparison_index, prose_comparison_index,
                                        reuse_wrapped_comparison)
from ddtp_queue_correct_worker import candidate_sha, sha


class WrappedComparisonTests(unittest.TestCase):
    def test_only_prose_reflow_is_reused_and_rebound(self):
        old = dict(package='old', original_short='Library', original_long='A library\n for files.',
                   candidate_short='Bibliotek', candidate_long='Ett bibliotek\n för filer.')
        old['source_sha256'] = sha(old['original_short'], old['original_long'])
        segments = [dict(index=i, verdict='equivalent', reason='Meaning matches') for i in range(2)]
        evidence = dict(package='old', source_sha256=old['source_sha256'],
                        candidate_sha256=candidate_sha(old), item=old, status='compared',
                        protocol='yeager-malin-source-v1', model='qwen3-local',
                        first=segments, second=segments, compared_at=10)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'evidence.json'
            path.write_text(json.dumps([evidence]))
            index = prose_comparison_index(exact_comparison_index([path]))
        new = dict(old, package='new', original_long='A library for files.',
                   candidate_long='Ett bibliotek för filer.')
        new['source_sha256'] = sha(new['original_short'], new['original_long'])
        result = reuse_wrapped_comparison(new, index, 'test')
        self.assertEqual(result['source_sha256'], new['source_sha256'])
        self.assertEqual(result['candidate_sha256'], candidate_sha(new))
        self.assertFalse(result['independent_account_review'])
        self.assertIsNone(reuse_wrapped_comparison(dict(new, candidate_long='Ett annat bibliotek.'), index, 'test'))
        self.assertIsNone(reuse_wrapped_comparison(dict(new, candidate_long='`Ett bibliotek` för filer.'), index, 'test'))
