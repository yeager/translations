import unittest
from ddtp_verify_public import difference_kind


class PublicDifferenceTests(unittest.TestCase):
    def test_initial_case_is_not_exact(self):
        self.assertEqual(difference_kind('Terminalmultiplexer',' text','terminalmultiplexer',' text'),
                         'initial_case_only')
    def test_reflow_is_allowed(self):
        self.assertEqual(difference_kind('Namn',' första\n raden','Namn',' första raden'),'match')
    def test_changed_body_is_not_case_only(self):
        self.assertEqual(difference_kind('Namn',' annat','namn',' text'),'short_and_long_differ')
        self.assertEqual(difference_kind('Namn',' annat','Namn',' text'),'long_differs')
    def test_technical_case_is_preserved(self):
        self.assertEqual(difference_kind('API',' text','Api',' text'),'short_differs')


if __name__=='__main__':unittest.main()

class MissingPublicTextTests(unittest.TestCase):
    def test_missing_translation_is_not_a_match(self):
        self.assertEqual(difference_kind(None,None,'Namn',' text'),'no_public_swedish')
