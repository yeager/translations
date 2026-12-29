import unittest
from ddtp_surface_language import issues


class SurfaceLanguageTests(unittest.TestCase):
    def test_preserves_module_identifiers(self):
        row = dict(original_long='Carp::Always and Archive::Extract',
                   candidate_long='Karp:: Alltid och Arkiv:Extract')
        self.assertTrue(any('Carp::Always' in x for x in issues(row)))
        self.assertTrue(any('Archive::Extract' in x for x in issues(row)))

    def test_valid_identifier(self):
        self.assertEqual([], issues(dict(original_long='Archive::Extract',
                                         candidate_long='Archive::Extract är en modul.')))

    def test_observed_errors(self):
        self.assertTrue(issues(dict(candidate_short='Perl modul',
                                    candidate_long='varning()ing och Caja- filhanteraren')))


if __name__ == '__main__':
    unittest.main()
