import unittest
from ddtp_advisory_triage import triage

class GroupedNumberTests(unittest.TestCase):
 def test_swedish_thousands(self):
  r=dict(package='test',original_short='Font',candidate_short='Teckensnitt',
         original_long='Over 35,000 glyphs and 21,000 letters.',
         candidate_long='Över 35 000 glyfer och 21\u00a0000 bokstäver.')
  self.assertFalse(any(i['kind']=='number' for i in triage(r)['issues']))
 def test_changed_number(self):
  r=dict(package='test',original_short='Font',candidate_short='Teckensnitt',
         original_long='Over 35,000 glyphs.',candidate_long='Över 36 000 glyfer.')
  self.assertTrue(any(i['kind']=='number' for i in triage(r)['issues']))
