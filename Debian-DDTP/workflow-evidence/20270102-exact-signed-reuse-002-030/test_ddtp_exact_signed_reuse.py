import hashlib
import unittest

from ddtp_exact_signed_reuse import english_index, translation_memory, unique_translation, drafts


class ExactSignedReuseTest(unittest.TestCase):
    def test_ambiguous_translation_is_not_selected(self):
        self.assertIsNone(unique_translation({('en', 'a'), ('ett annat', 'b')}))
        self.assertEqual(unique_translation({('ord', 'a'), ('ord', 'b')}), ('ord', ['a', 'b']))

    def test_invalid_english_md5_is_rejected(self):
        self.assertEqual(english_index([('bad', 'pkg', ['Description-en: Short', ' Long'])]), {})

    def test_only_complete_untranslated_matches(self):
        source = 'A library for processing structured data.'
        short = 'Processing library'
        english = {'old': (short, source), 'new': (short, source)}
        memory = translation_memory(english, [
            ('old', 'oldpkg', ['Description-sv: Bearbetningsbibliotek',
                              ' Ett bibliotek för bearbetning av strukturerade data.'])])
        rows = list(drafts(english, memory, [
            dict(beskrivnings_md5='new', paket='example', popcon_rank='1'),
            dict(beskrivnings_md5='old', paket='oldpkg', popcon_rank='2')], set()))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['package'], 'example')
        self.assertTrue(rows[0]['advisory_only'])


if __name__ == '__main__':
    unittest.main()
