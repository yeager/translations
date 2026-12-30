import unittest
from ddtp_advisory_triage import triage

class EmphasisTests(unittest.TestCase):
 def test_offlineimap_emphasis_preserves_other_identifiers(self):
  r=dict(package='offlineimap3',original_short='mail',candidate_short='e-post',
    original_long='Read mail how YOU want to with XML.',
    candidate_long='Läs e-post som DU vill med stöd.')
  issues=triage(r)['issues']
  self.assertTrue(any('XML' in str(i['detail']) for i in issues))
  self.assertFalse(any('YOU' in str(i['detail']) for i in issues))
