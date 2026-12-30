import unittest
from ddtp_local_translate import RISK
from ddtp_content_scope import requires_scope_review

class RiskContextTests(unittest.TestCase):
    def test_computational_verb(self):
        for text in ('exploit coarse-grained parallelism',
                     'exploit fine-grained parallelism',
                     'exploit multiple processors',
                     'exploit it accordingly and efficiently'):
            self.assertIsNone(RISK.search(text), text)

    def test_other_risk_terms_still_hold(self):
        for text in ('exploit development', 'exploit code',
                     'exploit multiple processors and malware',
                     'vulnerability scanner', 'pentest'):
            self.assertIsNotNone(RISK.search(text), text)
        self.assertTrue(requires_scope_review('offensive reconnaissance', ''))

if __name__ == '__main__':
    unittest.main()
