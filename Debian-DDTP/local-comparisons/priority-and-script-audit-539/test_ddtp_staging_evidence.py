import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_workbench_semantic_stage as stage
from ddtp_queue_correct_worker import candidate_sha, sha


class StagingEvidenceTests(unittest.TestCase):
    def test_passing_qa_publishes_exact_local_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            evidence=root/'evidence.json'
            evidence.write_text('[]')
            row=dict(package='example', original_short='Example',
                     original_long='A description.', language_checked=True,
                     candidate_short='Exempel',candidate_long='En beskrivning.')
            row['source_sha256']=sha(row['original_short'],row['original_long'])
            def qa(*args,**kwargs):
                batch=next(root.glob('DDTP-archive-yeager-reviewed-*.json'))
                report=dict(rows=[dict(package='example',all_five_reports_current=True,
                                       lint_errors=[])])
                batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(report))
            entry=dict(manual_note='Källjämförd lokal text',compared_at=123)
            with patch.object(stage,'ROOT',root), patch.object(stage,'EVIDENCE',evidence), \
                    patch.object(stage.subprocess,'run',side_effect=qa):
                stage.stage([(row,entry)])
            records=json.loads(evidence.read_text())
            self.assertEqual(len(records),1)
            self.assertEqual(records[0]['candidate_sha256'],candidate_sha(row))
            self.assertEqual(records[0]['review_method'],'local_assistant_source_comparison')


if __name__=='__main__':unittest.main()
