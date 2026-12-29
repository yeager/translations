import unittest
from unittest.mock import patch
from ddtp_model_correction_proposals import deterministic_proposal

class ProposalTests(unittest.TestCase):
    def row(self):
        return dict(original_short='Development headers', original_long='This package contains files.',
                    candidate_short='utvecklingsrubriker', candidate_long=' Denna paket innehåller filer.')
    @patch('ddtp_model_correction_proposals.validate')
    def test_repairs_without_attestation(self, validate):
        result = deterministic_proposal(self.row())
        self.assertEqual(result['candidate_short'], 'headerfiler för utveckling')
        self.assertEqual(result['candidate_long'], ' Detta paket innehåller filer.')
        self.assertNotIn('second_pass_checked', result)
        validate.assert_called_once()
    def test_requires_matching_source(self):
        row = dict(self.row(), original_short='Other', original_long='Other text.')
        self.assertIsNone(deterministic_proposal(row))

if __name__ == '__main__':
    unittest.main()
