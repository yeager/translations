import unittest
from ddtp_signed_paragraph_memory import apply as signed
from ddtp_curated_paragraph_memory import apply as curated
from ddtp_signed_short_memory import apply as short


class ReviewedMemoryTests(unittest.TestCase):
    def test_reviewed_revision_is_never_rewritten(self):
        item = dict(original_short='Example', original_long=' A source paragraph.',
                    candidate_short='Exempel', candidate_long=' En granskad text.',
                    local_comparison_report='review.json')
        for apply, memory in [(signed, {'A source paragraph.': ['Annat', 'a'*32]}),
                              (curated, {'A source paragraph.': ('Annat', {})}),
                              (short, {'Example': ('Annat', 'a'*32)})]:
            self.assertEqual(apply(item, memory), item)

    def test_explicit_target_list_is_preserved(self):
        item = dict(original_long=' A source paragraph.',
                    candidate_long=' Lista:\n  - Första\n  - Andra')
        self.assertEqual(signed(item, {'A source paragraph.': ['Annat', 'a'*32]}), item)
        self.assertEqual(curated(item, {'A source paragraph.': ('Annat', {})}), item)


if __name__ == '__main__':
    unittest.main()
