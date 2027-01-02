import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ddtp_import_compared_drafts import local_evidence, digest, TOOLS
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_workbench_semantic_stage import comparison_metadata


class ComparedImportTests(unittest.TestCase):
    def fixture(self, root):
        row=dict(package='example',original_short='Example',original_long=' Description.',
                 candidate_short='Exempel',candidate_long=' Beskrivning.')
        row['source_sha256']=sha(row['original_short'],row['original_long'])
        row['description_md5']=hashlib.md5((row['original_short']+'\n'+row['original_long']+'\n').encode()).hexdigest()
        source=row['source_sha256']; candidate=candidate_sha(row)
        batch=root/'batch.json';batch.write_text(json.dumps([row]))
        qa=root/'batch-alla-granskningar.json'
        qa.write_text(json.dumps(dict(batch_sha256=digest(batch),rows=[dict(package='example',
          source_sha256=source,candidate_sha256=candidate,all_five_reports_current=True,
          tools_current=dict.fromkeys(TOOLS,True),lint_errors=[],lint_warnings=[])])))
        report=root/'comparison.json'
        report.write_text(json.dumps(dict(batch='batch.json',batch_sha256=digest(batch),qa_sha256=digest(qa),
          signed_source_verified=True,timestamp=123,rows=[dict(package='example',source_sha256=source,
          candidate_sha256=candidate,finding='semantically_equivalent',note='Meaning retained.')])) )
        row.update(local_comparison_report=report.name,local_comparison_sha256=digest(report))
        return row,source,candidate,qa

    def test_exact_evidence_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);row,s,c,qa=self.fixture(root)
            evidence=local_evidence(row,s,c,root)
            self.assertIsNotNone(evidence)
            self.assertFalse(comparison_metadata(evidence)['second_pass_checked'])
            self.assertIsNone(local_evidence(dict(row,candidate_short='Annat'),s,c,root))
            qa.write_text('{}')
            self.assertIsNone(local_evidence(row,s,c,root))

    def test_untrusted_path_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);row,s,c,_=self.fixture(root)
            self.assertIsNone(local_evidence(dict(row,local_comparison_report='../comparison.json'),s,c,root))


if __name__ == '__main__':
    unittest.main()
