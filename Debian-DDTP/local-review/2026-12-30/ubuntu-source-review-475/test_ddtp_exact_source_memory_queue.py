import unittest
from collections import defaultdict

from ddtp_exact_source_memory_queue import add, match, partial_suggestions, suggestions
from ddtp_queue_correct_worker import sha


class ExactSourceMemoryTests(unittest.TestCase):
    def test_conflicting_targets_are_not_reused(self):
        memory = defaultdict(dict)
        add(memory, 'paragraph', 'A  paragraph', 'En text', {'package': 'a'})
        self.assertEqual(match(memory, 'paragraph', 'A paragraph')['text'], 'En text')
        add(memory, 'paragraph', 'A paragraph', 'En annan text', {'package': 'b'})
        self.assertIsNone(match(memory, 'paragraph', 'A paragraph'))

    def test_partial_hints_never_become_complete_drafts(self):
        memory = defaultdict(dict)
        add(memory, 'paragraph', 'First paragraph', 'Första stycket', {'package': 'a'})
        row = dict(package='example', popcon_rank=1, original_short='Example',
                   original_long='First paragraph\n .\nSecond paragraph',
                   live_source_checked=True)
        row['source_sha256'] = sha(row['original_short'], row['original_long'])
        self.assertEqual(list(suggestions([row], memory, set())), [])
        hints = list(partial_suggestions([row], memory, set()))
        self.assertEqual(hints[0]['paragraph_hints'][0]['index'], 0)
        self.assertTrue(hints[0]['requires_context_review'])
        self.assertEqual(list(partial_suggestions([row], memory,
                         {('example', row['source_sha256'])})), [])


if __name__ == '__main__':
    unittest.main()
