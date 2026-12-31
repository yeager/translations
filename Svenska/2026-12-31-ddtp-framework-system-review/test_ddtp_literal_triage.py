import unittest

from ddtp_advisory_triage import tokens, triage


class LiteralTriageTests(unittest.TestCase):
    def test_translated_note_heading_with_colon(self):
        row = dict(package="test", original_short="description", candidate_short="beskrivning",
                   original_long="NOTE: Use XTEST.", candidate_long="Obs! Använd XTEST.")
        self.assertEqual(triage(row)["issues"], [])

    def test_command_flags_and_formats(self):
        self.assertEqual(tokens("Use --dry-run or --output_file", "flag"),
                         {"--dry-run", "--output_file"})
        self.assertEqual(tokens("Value %s and %d, 100% complete", "format"),
                         {"%s", "%d"})

    def test_substitution_and_url_escapes(self):
        self.assertEqual(tokens("${dlopen:Depends|Recommends|Suggests}", "substitution"),
                         {"${dlopen:Depends|Recommends|Suggests}"})
        self.assertEqual(tokens("https://example.org/a%20b?q=%ab", "format"), set())

    def test_translated_flag_is_reported(self):
        row = dict(package="test", original_short="tool", candidate_short="verktyg",
                   original_long="Use --dry-run with %s and ${name}.",
                   candidate_long="Använd --testkörning med %s och ${name}.")
        issues = triage(row)["issues"]
        self.assertIn(dict(paragraph=0, kind="flag", detail=["--dry-run"]), issues)

    def test_preserved_literals_pass(self):
        row = dict(package="test", original_short="tool", candidate_short="verktyg",
                   original_long="Use --dry-run with %s and ${name}.",
                   candidate_long="Använd --dry-run med %s och ${name}.")
        self.assertEqual(triage(row)["issues"], [])


if __name__ == "__main__":
    unittest.main()
