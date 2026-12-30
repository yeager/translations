import unittest
from unittest.mock import patch
from ddtp_queue_correct_worker import sha
from ddtp_workbench_semantic_stage import memory_draft


class MemoryDraftTests(unittest.TestCase):
    def row(self):
        short = 'Small image library'
        long = 'This package contains a small image library.'
        return dict(package='libexample', popcon_rank=10, description_id=123,
                    description_md5='abc', original_short=short, original_long=long,
                    source_sha256=sha(short, long), candidate_short='Litet bildbibliotek',
                    candidate_long=' Detta paket innehåller ett litet bildbibliotek.',
                    live_source_checked=True, provenance='local_model_with_exact_memory_suggestions',
                    memory_short={'origin': 'reviewed'}, memory_paragraphs=[None])

    def test_memory_suggestion_still_requires_second_pass(self):
        row = self.row()
        result = memory_draft(row)
        self.assertIsNotNone(result)
        self.assertEqual(result['draft_variant'], 'memory')
        self.assertFalse(result['second_pass_checked'])
        self.assertEqual(result['source_sha256'], row['source_sha256'])

    def test_stale_source_is_rejected(self):
        self.assertIsNone(memory_draft(dict(self.row(), source_sha256='wrong')))

    def test_no_memory_provenance_is_rejected(self):
        self.assertIsNone(memory_draft(dict(self.row(), memory_short=None, memory_paragraphs=[])))
        self.assertIsNone(memory_draft(dict(self.row(), provenance='unknown')))

    def test_unchecked_source_is_rejected(self):
        self.assertIsNone(memory_draft(dict(self.row(), live_source_checked=False)))


if __name__ == '__main__':
    unittest.main()
