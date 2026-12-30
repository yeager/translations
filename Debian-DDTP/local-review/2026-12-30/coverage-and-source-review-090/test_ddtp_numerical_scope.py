import unittest
from ddtp_local_translate import RISK

class NumericalScopeTests(unittest.TestCase):
    def test_exact_numerical_context(self):
        self.assertIsNone(RISK.search('methods to do a brute force search of the confidence intervals and correlations'))
    def test_other_risk_terms_still_match(self):
        self.assertIsNotNone(RISK.search('brute force password attacks'))
        self.assertIsNotNone(RISK.search('brute force search of the confidence intervals and correlations; malware'))

if __name__=='__main__':unittest.main()
