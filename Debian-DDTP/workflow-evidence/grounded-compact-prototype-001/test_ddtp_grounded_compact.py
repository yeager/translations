import unittest
from ddtp_grounded_compact import decode, grounded_quote


class GroundedTests(unittest.TestCase):
    pairs = [('A library for image editing', 'Ett bibliotek för bildredigering'),
             ('Supports audio playback', 'Stöder ljuduppspelning')]

    def good(self):
        return {'s': [{'i': 0, 'v': 'E', 'en': 'image editing', 'sv': 'bildredigering'},
                      {'i': 1, 'v': 'E', 'en': 'audio playback', 'sv': 'ljuduppspelning'}]}

    def test_exact(self):
        self.assertEqual(len(decode(self.good(), self.pairs)), 2)

    def test_incomplete(self):
        data = self.good()
        data['s'].pop()
        with self.assertRaises(ValueError):
            decode(data, self.pairs)

    def test_invented_and_generic(self):
        for quote in ['invented text', 'same meaning', 'library for audio']:
            data = self.good()
            data['s'][0]['en'] = quote
            with self.assertRaises(ValueError):
                decode(data, self.pairs)
        self.assertFalse(grounded_quote('This package', 'This package contains files'))
        self.assertFalse(grounded_quote('library', 'A library for image editing'))

    def test_index_and_verdict(self):
        for key, value in [('i', 1), ('i', False), ('v', 'X')]:
            data = self.good()
            data['s'][0][key] = value
            with self.assertRaises(ValueError):
                decode(data, self.pairs)

    def test_both_languages_required(self):
        data = self.good()
        data['s'][0]['sv'] = 'image editing'
        with self.assertRaises(ValueError):
            decode(data, self.pairs)

    def test_non_object_and_extra_fields(self):
        for data in [None, {'s': [], 'extra': 1}]:
            with self.assertRaises(ValueError):
                decode(data, self.pairs)


if __name__ == '__main__':
    unittest.main()
