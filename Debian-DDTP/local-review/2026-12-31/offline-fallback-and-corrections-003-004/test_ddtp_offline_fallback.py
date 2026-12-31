import hashlib
import unittest

from ddtp_offline_fallback import join


class FallbackTests(unittest.TestCase):
    def test_only_exact_signed_sources_are_joined(self):
        short, long = 'A tool', ' A description.'
        md5 = hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()
        draft = dict(package='p', popcon_rank=1, original_short=short,
                     original_paragraphs=['A description.'])
        ref = dict(candidate_short='Ett verktyg', candidate_paragraphs=['En beskrivning.'])
        refs = {(md5, 'p'): (draft, ref)}
        lines = ['Description-en: '+short, long]
        rows = list(join(refs, [(md5, 'p', lines)]))
        self.assertEqual(len(rows), 1)
        self.assertIsNone(rows[0]['description_id'])
        self.assertFalse(rows[0]['live_source_checked'])
        self.assertEqual(list(join(refs, [(md5, 'p', [lines[0], ' Changed.'])])), [])
        self.assertEqual(list(join(refs, [(md5, 'other', lines)])), [])


if __name__ == '__main__':
    unittest.main()
