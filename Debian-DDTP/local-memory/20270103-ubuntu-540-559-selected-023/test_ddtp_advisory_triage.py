import unittest
from ddtp_advisory_triage import tokens, triage, locale_inventory

class TokenTests(unittest.TestCase):
    def test_astroalign_spelled_out_count_requires_exact_revision(self):
        import json
        from pathlib import Path
        rows = json.loads(Path('DDTP-ubuntu-reuse-local-audit-003-extension-540-559-followup-v1.json').read_text())
        row = next(r for r in rows if r['package'] == 'python3-astroalign')
        self.assertFalse(any(i['kind'] == 'number' for i in triage(row)['issues']))
        changed = dict(row, candidate_long=row['candidate_long'] + ' Ändrad.')
        self.assertTrue(any(i['kind'] == 'number' for i in triage(changed)['issues']))

    def test_phpab_reviewed_cli_translation_is_revision_scoped(self):
        import json
        from pathlib import Path
        rows = json.loads(Path('DDTP-ubuntu-reuse-local-audit-003-extension-520-539-followup-v4.json').read_text())
        row = next(r for r in rows if r['package'] == 'phpab')
        self.assertFalse(any('CLI' in str(i) for i in triage(row)['issues']))
        changed = dict(row, candidate_long=row['candidate_long'] + ' Changed.')
        self.assertTrue(any('CLI' in str(i) for i in triage(changed)['issues']))

    def test_perl_quotation_is_not_backtick_code(self):
        self.assertEqual(tokens("A `template' and `fill in' a template", 'code'), set())

    def test_translated_imlib_emphasis_keeps_other_identifiers(self):
        row = dict(package='test', original_short='library', candidate_short='bibliotek',
                   original_long='ALL of these operations FAST using XTEST.',
                   candidate_long='Alla dessa operationer utförs SNABBT med Xlib.')
        issues = triage(row)['issues']
        self.assertTrue(any('XTEST' in str(issue) for issue in issues))
        self.assertFalse(any('FAST' in str(issue) for issue in issues))

    def test_backtick_code_is_preserved(self):
        self.assertEqual(tokens('Use `foo()` here', 'code'), {'foo()'})

    def test_locale_list_detects_added_and_missing_codes(self):
        source = 'am, ar, bg, ca, cs, da, de, el, en-GB, es, fi, fr'
        target = source.replace('fr', 'sv')
        row = dict(package='test', original_short='languages', candidate_short='språk',
                   original_long=source, candidate_long=target)
        issue = next(i for i in triage(row)['issues'] if i['kind'] == 'locale_list')
        self.assertEqual(issue['detail'], {'missing': ['fr'], 'added': ['sv']})
        self.assertFalse(locale_inventory('this is ordinary prose, with words'))

if __name__ == '__main__':
    unittest.main()
