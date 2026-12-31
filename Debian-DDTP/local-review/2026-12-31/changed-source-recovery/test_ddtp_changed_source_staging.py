import hashlib
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import ddtp_changed_source_recovery as recovery
import ddtp_workbench_semantic_stage as stage
from ddtp_queue_correct_worker import sha, candidate_sha


class ChangedSourceStagingTest(unittest.TestCase):
    def test_verified_new_source_replaces_evidence_only_after_qa(self):
        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            root = Path(tmp)
            evidence = root / 'evidence.json'
            evidence.write_text(json.dumps([dict(package='example', source_sha256='old',
                                                  candidate_sha256='old-candidate')]))
            journal = root / 'journal.jsonl'
            journal.write_text(json.dumps(dict(package='example', status='saved_verified',
                source_sha256='old', candidate_sha256='old-candidate', description_id=1)) + '\n')
            row = dict(package='example', original_short='New source', original_long=' New text.',
                       candidate_short='Ny källa', candidate_long=' Ny text.',
                       description_id=2, live_source_checked=True, language_checked=True)
            row['source_sha256'] = sha(row['original_short'], row['original_long'])
            manifest = root / 'manifest.json'
            for obj, attr, value in ((stage, 'ROOT', root), (stage, 'EVIDENCE', evidence),
                    (recovery, 'JOURNAL', journal), (recovery, 'MANIFEST', manifest)):
                stack.enter_context(patch.object(obj, attr, value))
            stack.enter_context(patch.object(stage, 'source_held', return_value=False))
            stack.enter_context(patch.object(stage, 'blocked_revisions', return_value=set()))
            stack.enter_context(patch.object(stage, 'validate'))
            stack.enter_context(patch('ddtp_surface_language.issues', return_value=[]))
            def qa(command, **kwargs):
                batch = Path(command[-1])
                report = dict(rows=[dict(package='example', all_five_reports_current=True, lint_errors=0)])
                batch.with_name(batch.stem + '-alla-granskningar.json').write_text(json.dumps(report))
            stack.enter_context(patch.object(stage.subprocess, 'run', side_effect=qa))
            proof = recovery.replacement_for(row)
            stage.stage([(row, dict(manual_note='Source compared', compared_at=1,
                                    changed_source_replacement=proof))])
            self.assertEqual(json.loads(manifest.read_text())['example'], proof)
            self.assertEqual(json.loads(evidence.read_text())[0]['candidate_sha256'], candidate_sha(row))
            self.assertTrue((root / 'DDTP-language-review-replacements.jsonl').exists())


if __name__ == '__main__':
    unittest.main()
