import unittest
from ddtp_structure_gate import architecture_issues, structure_issues

class ArchitectureTests(unittest.TestCase):
    def test_wrong_debian_architecture(self):
        issues = architecture_issues('openjdk-25-jre-headless for loong64',
                                     'openjdk-25-jre-headless för riscv64')
        self.assertEqual(issues[0]['missing'], ['loong64'])
        self.assertEqual(issues[0]['added'], ['riscv64'])

    def test_literal_names_survive_wrapping(self):
        self.assertFalse(architecture_issues('for amd64 and\n arm64', 'för arm64 och amd64'))

    def test_no_substring_match(self):
        self.assertFalse(architecture_issues('alphaquality', 'alfakvalitet'))

    def test_structure_gate_reports_change(self):
        self.assertTrue(structure_issues('runtime for riscv64', 'körmiljö för loong64'))

if __name__ == '__main__':
    unittest.main()
