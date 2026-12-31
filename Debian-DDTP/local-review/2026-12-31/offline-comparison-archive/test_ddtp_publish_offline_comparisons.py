import json
import unittest
from ddtp_publish_offline_comparisons import record
from ddtp_queue_correct_worker import sha, candidate_sha


class ComparisonArchiveTest(unittest.TestCase):
    def setUp(self):
        self.item = dict(package='example', original_short='A tool',
                         original_long=' A description.', candidate_short='Ett verktyg',
                         candidate_long=' En beskrivning.')
        self.source = sha(self.item['original_short'], self.item['original_long'])
        self.item['source_sha256'] = self.source
        self.candidate = candidate_sha(self.item)
        segments = [dict(index=i, verdict='equivalent', reason='Meaning matches')
                    for i in range(2)]
        self.entry = dict(package='example', source_sha256=self.source,
                          candidate_sha256=self.candidate, item=self.item,
                          status='compared', first=segments, second=segments)

    def test_exact_comparison_only(self):
        args = ('example', self.source, self.candidate)
        self.assertIsNotNone(record(*args, json.dumps(self.entry)))
        self.assertIsNone(record('example', self.source, 'changed', json.dumps(self.entry)))
        self.entry['second'] = []
        self.assertIsNone(record(*args, json.dumps(self.entry)))

    def test_manual_pass_is_labelled(self):
        self.entry.update(status='local_assistant_compared', manual_note='Source compared')
        result = record('example', self.source, self.candidate, json.dumps(self.entry))
        self.assertEqual(result['metadata']['local_comparison_passes'], 1)
        self.assertFalse(result['publication_verified'])
        self.assertFalse(result['independent_account_review'])


if __name__ == '__main__':
    unittest.main()
