import json
import tempfile
import unittest
from pathlib import Path
from ddtp_agent_review_evidence import digest, text_hash, verified_finding, verified_pass


class AgentEvidenceTests(unittest.TestCase):
    def test_exact_hashes_and_verdict_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            item=dict(package='example',original_short='Example',original_long=' Description.',
                      candidate_short='Exempel',candidate_long=' Beskrivning.')
            source=text_hash(item['original_short'],item['original_long'])
            candidate=text_hash(item['candidate_short'],item['candidate_long'])
            batch=root/'batch.json';batch.write_text(json.dumps([item]))
            finding=dict(package='example',source_sha256=source,candidate_sha256=candidate,
                         verdict='equivalent',note='Both describe an example.')
            report=root/'malin-independent-1.json'
            report.write_text(json.dumps(dict(batch=batch.name,batch_sha256=digest(batch),
                reviewer='separate-agent-malin-role',scope='local only',rows=[finding])))
            h=digest(report)
            self.assertEqual(verified_finding(report.name,h,item,source,candidate,root),finding)
            self.assertIsNone(verified_finding('../'+report.name,h,item,source,candidate,root))
            self.assertIsNone(verified_finding(report.name,h,item,source,'wrong',root))
            batch.write_text('[]')
            self.assertIsNone(verified_finding(report.name,h,item,source,candidate,root))

    def test_no_model_or_account_claim_from_agent_flag_alone(self):
        self.assertFalse(verified_pass(dict(separate_local_comparison=dict(
            method='separate_local_agent',passed=True,report='missing.json',report_sha256='bad'))))


if __name__ == '__main__':
    unittest.main()
