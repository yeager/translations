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


class RetryTests(unittest.TestCase):
    @patch('ddtp_model_correction_proposals.deterministic_proposal', return_value={'candidate': 'fixed'})
    def test_one_retry_for_new_rule(self, _):
        from ddtp_workbench_semantic_stage import correction_already_attempted
        key = ('pkg', 'source', 'candidate')
        self.assertFalse(correction_already_attempted(key, {'item': 1}, {key}, set()))
        self.assertTrue(correction_already_attempted(key, {'item': 1}, {key}, {key}))

class GroupEvidenceTests(unittest.TestCase):
    @patch('ddtp_workbench_semantic_stage.draft_groups', side_effect=lambda jobs: [jobs])
    @patch('ddtp_workbench_semantic_stage.compare_draft_group',
           return_value=[{'package': 'pkg', 'status': 'needs_check'}])
    def test_retains_parent_without_upgrading_verdict(self, compare, groups):
        from ddtp_workbench_semantic_stage import compare_grammar_groups
        result = list(compare_grammar_groups([('row', 'origin')], {'pkg': 'old-hash'}))
        self.assertEqual(result[0]['status'], 'needs_check')
        self.assertEqual(result[0]['parent_sha256'], 'old-hash')
        self.assertEqual(result[0]['proposal_method'], 'deterministic_grammar_v1')

if __name__ == '__main__':
    unittest.main()
