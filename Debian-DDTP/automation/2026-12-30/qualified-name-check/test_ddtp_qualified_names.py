import unittest
from ddtp_advisory_triage import triage

class QualifiedNamesTest(unittest.TestCase):
    def test_translated_module_name_is_flagged(self):
        row = dict(package='example', original_short='Library', candidate_short='Bibliotek',
                   original_long=' Uses Compress::Raw::Bzip2 and My::Site::User.',
                   candidate_long=' Använder Kompress::Raw::Bzip2 och Min::Site::Användare.')
        issues = triage(row)['issues']
        names = [name for issue in issues if issue['kind'] == 'qualified_name'
                 for name in issue['detail']]
        self.assertIn('Compress::Raw::Bzip2', names)
        self.assertIn('My::Site::User', names)

    def test_unchanged_names_pass(self):
        row = dict(package='example', original_short='Library', candidate_short='Bibliotek',
                   original_long=' Uses Compress::Raw::Bzip2.',
                   candidate_long=' Använder Compress::Raw::Bzip2.')
        self.assertFalse(any(i['kind'] == 'qualified_name' for i in triage(row)['issues']))

if __name__ == '__main__':
    unittest.main()
