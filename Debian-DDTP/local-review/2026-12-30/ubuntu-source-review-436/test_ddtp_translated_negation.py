import unittest
from ddtp_advisory_triage import triage

class TranslatedNegationTests(unittest.TestCase):
    def test_emphasis_translated(self):
        row=dict(package='test',original_short='library',candidate_short='bibliotek',
                 original_long='NOTHING else. This is NOT Linux-specific. XML remains.',
                 candidate_long='INGET annat. Detta är INTE Linux-specifikt. XML kvarstår.')
        issues=triage(row)['issues']
        self.assertFalse(any(i['kind']=='identifier' and
            any(t in str(i['detail']) for t in ('NOTHING','NOT')) for i in issues))

    def test_missing_identifier_still_reported(self):
        row=dict(package='test',original_short='library',candidate_short='bibliotek',
                 original_long='NOTHING else. XML support.',
                 candidate_long='INGET annat. Stöd.')
        self.assertTrue(any('XML' in str(i['detail']) for i in triage(row)['issues']))

    def test_translated_full_keeps_unicode(self):
        row=dict(package='test',original_short='Library with FULL Unicode support',
                 candidate_short='Bibliotek med fullständigt Unicode-stöd',
                 original_long='Supports XML.',candidate_long='Har stöd.')
        issues=triage(row)['issues']
        self.assertTrue(any('XML' in str(i['detail']) for i in issues))
        self.assertFalse(any('FULL' in str(i['detail']) for i in issues))
