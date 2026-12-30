import unittest
from ddtp_structure_gate import structure_issues


class LiteralToolListTests(unittest.TestCase):
    source = 'This package contains text formatting tools\n troff, nroff, tbl, eqn, and pic.'

    def test_detects_misspelled_command(self):
        issues = structure_issues(self.source, ' Verktygen troff, nroff, tbl, wqn och pic.')
        self.assertIn(dict(kind='literal_tool_list', paragraph=0, missing=['eqn']), issues)

    def test_accepts_preserved_names(self):
        self.assertEqual(structure_issues(self.source, ' Verktygen troff, nroff, tbl, eqn och pic.'), [])

    def test_ordinary_prose_is_unchanged(self):
        self.assertEqual(structure_issues('A collection of useful tools.', 'En samling användbara verktyg.'), [])


if __name__ == '__main__':
    unittest.main()
