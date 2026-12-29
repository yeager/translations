import unittest
from ddtp_surface_language import untranslated_parts

class UntranslatedTests(unittest.TestCase):
 def test_unchanged_english_paragraph(self):
  r=dict(original_short='Tools for arrays',candidate_short='Verktyg för arrayer',
         original_long='This library supports arrays.',candidate_long=' This library supports arrays.')
  self.assertTrue(untranslated_parts(r))
 def test_identifier_is_not_prose(self):
  r=dict(original_short='GNU R',candidate_short='GNU R',
         original_long='Use API::Name.',candidate_long='Använd API::Name.')
  self.assertFalse(untranslated_parts(r))
 def test_partial_english(self):
  r=dict(original_short='Tools',candidate_short='Verktyg',
         original_long='Parses http request data.',candidate_long=' Parses http request data. Tolkar data.')
  self.assertTrue(untranslated_parts(r))

if __name__=='__main__':unittest.main()
