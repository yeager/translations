import unittest
from ddtp_offline_review import qa_row_usable


class OfflineQAGateTests(unittest.TestCase):
    def test_requires_current_clean_hash_bound_reports(self):
        check=dict(all_five_reports_current=True,lint_errors=[],lint_warnings=[],
                   source_sha256='source',candidate_sha256='candidate')
        self.assertTrue(qa_row_usable(check,'source','candidate'))
        for change in (dict(lint_warnings=['term']),dict(lint_errors=['error']),
                       dict(all_five_reports_current=False),dict(candidate_sha256='old')):
            self.assertFalse(qa_row_usable(dict(check,**change),'source','candidate'))


if __name__ == '__main__':
    unittest.main()
