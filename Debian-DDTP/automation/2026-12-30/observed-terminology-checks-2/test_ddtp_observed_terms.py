import unittest
from ddtp_surface_language import issues

class ObservedTermsTest(unittest.TestCase):
    def test_source_bound_errors(self):
        for en, sv in [('Cairo','Kairos'), ('Vamp','vampyrvärdar'),
                       ('scatter plots','3D-spridare'), ('running kernel','löpande kärna'),
                       ('statement handles','uttalande handtag'),
                       ('reader and writer','läsare och författare')]:
            with self.subTest(en=en):
                self.assertTrue(issues(dict(original_short=en, original_long='',
                    candidate_short=sv, candidate_long='')))

    def test_product_names_preserved(self):
        self.assertFalse(issues(dict(original_short='Cairo', original_long='',
            candidate_short='Cairo', candidate_long='')))

if __name__ == '__main__':
    unittest.main()
