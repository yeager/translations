import unittest
from ddtp_advisory_triage import triage

class TranslatedHeadingTests(unittest.TestCase):
 def test_headings_preserve_other_identifiers(self):
  r=dict(package='test',original_short='server',candidate_short='server',
    original_long='STANDARD HTTP MODULES: FASTCGI, XML',
    candidate_long='STANDARDMODULER FÖR HTTP: FASTCGI')
  missing=[i['detail'] for i in triage(r)['issues'] if i['kind']=='identifier']
  self.assertTrue(any('XML' in x for x in missing))
  self.assertFalse(any('STANDARD' in x or 'MODULES' in x for x in missing))
 def test_unrelated_note_not_suppressed(self):
  r=dict(package='test',original_short='server',candidate_short='server',
    original_long='NOTE XML required',candidate_long='Obs! Stöd saknas')
  self.assertTrue(any('XML' in str(i['detail']) for i in triage(r)['issues']))
