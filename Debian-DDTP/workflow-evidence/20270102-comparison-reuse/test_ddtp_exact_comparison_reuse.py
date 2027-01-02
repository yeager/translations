import json
import tempfile
import unittest
from pathlib import Path

from ddtp_exact_comparison_reuse import exact_comparison_index, reuse_exact_comparison
from ddtp_queue_correct_worker import candidate_sha, sha


class ExactComparisonReuseTests(unittest.TestCase):
    def test_only_complete_identical_text_can_be_reused(self):
        item = dict(package='old', original_short='Library', original_long='A library.',
                    candidate_short='Bibliotek', candidate_long='Ett bibliotek.')
        item['source_sha256'] = sha(item['original_short'], item['original_long'])
        part = [dict(index=i, verdict='equivalent', reason='Meaning matches') for i in range(2)]
        evidence = dict(package='old', source_sha256=item['source_sha256'],
                        candidate_sha256=candidate_sha(item), item=item, status='compared',
                        protocol='yeager-malin-source-v1', model='qwen3-local',
                        first=part, second=part, compared_at=10)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'evidence.json'
            path.write_text(json.dumps([evidence, dict(evidence, second=part[:1])]))
            index = exact_comparison_index([path])
        target = dict(item, package='new')
        reused = reuse_exact_comparison(target, index, 'offline')
        self.assertEqual(reused['reused_from']['package'], 'old')
        self.assertFalse(reused['independent_account_review'])
        self.assertEqual(reused['compared_at'], 10)
        self.assertIsNone(reuse_exact_comparison(dict(target, candidate_long='Annan text.'),
                                                 index, 'offline'))
        self.assertEqual(sum(map(len, index.values())), 1)


if __name__ == '__main__':
    unittest.main()
