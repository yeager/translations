import sqlite3
import unittest

from ddtp_signed_paragraph_memory import apply


class ParagraphMemoryTests(unittest.TestCase):
    def test_exact_paragraph_only_and_no_review_claim(self):
        source = 'A reusable English paragraph with a precise meaning.'
        item = dict(original_long=' '+source, candidate_long=' En gammal översättning.',
                    language_checked=True, second_pass_checked=True)
        revised = apply(item, {source: ['En återanvändbar svensk text.', 'a'*32]})
        self.assertIn('återanvändbar', revised['candidate_long'])
        self.assertFalse(revised['language_checked'])
        self.assertFalse(revised['second_pass_checked'])
        self.assertEqual(revised['signed_paragraph_references'][0]['description_md5'], 'a'*32)
        self.assertEqual(apply(item, {source.lower(): ['Fel', 'b'*32]}), item)

    def test_misaligned_paragraphs_are_unchanged(self):
        item = dict(original_long=' First paragraph.\n .\n Second paragraph.',
                    candidate_long=' En enda paragraf.')
        self.assertEqual(apply(item, {}), item)


if __name__ == '__main__':
    unittest.main()
