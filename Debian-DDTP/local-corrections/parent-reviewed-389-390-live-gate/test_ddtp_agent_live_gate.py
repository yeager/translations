import unittest
from unittest.mock import patch
from ddtp_write_gate import documented_local_agent_review, _documented_decision, _review_package
from ddtp_queue_correct_worker import sha,candidate_sha


class AgentLiveGateTests(unittest.TestCase):
    def setUp(self):
        self.item=dict(package='example',original_short='Example',original_long=' Description.',
                       candidate_short='Exempel',candidate_long=' Beskrivning.')
        self.item['source_sha256']=sha(self.item['original_short'],self.item['original_long'])
        self.entry=dict(package='example',source_sha256=self.item['source_sha256'],
                        candidate_sha256=candidate_sha(self.item))

    def test_requires_both_exact_comparisons_and_no_hold(self):
        with patch('ddtp_import_compared_drafts.local_evidence',return_value=True), \
             patch('ddtp_agent_review_evidence.verified_pass',return_value=False), \
             patch('ddtp_package_flags.blocked_revisions',return_value=set()):
            with self.assertRaises(PermissionError):
                with documented_local_agent_review(self.item,self.entry): pass

    def test_context_is_scoped_and_reset(self):
        with patch('ddtp_import_compared_drafts.local_evidence',return_value=True), \
             patch('ddtp_agent_review_evidence.verified_pass',return_value=True), \
             patch('ddtp_package_flags.blocked_revisions',return_value=set()):
            with documented_local_agent_review(self.item,self.entry):
                self.assertEqual(_review_package.get(),'example')
                self.assertEqual(_documented_decision.get()['account'],'malin')
            self.assertIsNone(_review_package.get())
            self.assertIsNone(_documented_decision.get())

    def test_held_revision_denied(self):
        key=('example',self.entry['source_sha256'],self.entry['candidate_sha256'])
        with patch('ddtp_import_compared_drafts.local_evidence',return_value=True), \
             patch('ddtp_agent_review_evidence.verified_pass',return_value=True), \
             patch('ddtp_package_flags.blocked_revisions',return_value={key}):
            with self.assertRaises(PermissionError):
                with documented_local_agent_review(self.item,self.entry): pass


if __name__ == '__main__': unittest.main()
