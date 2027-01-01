import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import ddtp_workbench_semantic_stage as stage
from ddtp_queue_correct_worker import sha,candidate_sha


class StageReviewFlagTests(unittest.TestCase):
    def setUp(self):
        self.row=dict(package='gzip',original_short='Compression tool',
                      original_long='Compress files.',candidate_short='Komprimeringsverktyg',
                      candidate_long='Komprimera filer.',language_checked=False)
        self.row['source_sha256']=sha(self.row['original_short'],self.row['original_long'])
        parts=[dict(index=i,verdict='equivalent',reason='Meaning matches') for i in range(2)]
        self.entry=dict(package='gzip',source_sha256=self.row['source_sha256'],
            candidate_sha256=candidate_sha(self.row),status='compared',
            protocol='yeager-malin-source-v1',compared_at=123,item=self.row,
            first=parts,second=parts)

    def test_complete_comparison_sets_flag(self):
        row=stage.reviewed_stage_row(self.row,self.entry)
        self.assertTrue(row['language_checked'])
        self.assertTrue(row['second_pass_checked'])
        self.assertFalse(self.row['language_checked'])

    def test_incomplete_or_changed_comparison_rejected(self):
        self.entry['second']=[]
        with self.assertRaises(ValueError):stage.reviewed_stage_row(self.row,self.entry)
        self.entry['second']=self.entry['first']
        self.row['candidate_short']='Ändrad'
        with self.assertRaises(ValueError):stage.reviewed_stage_row(self.row,self.entry)

    def test_bad_row_does_not_stop_batch(self):
        self.entry['status']='needs_check'
        with patch.object(stage,'append') as append, patch.object(stage,'blocked_revisions',return_value=set()):
            stage.stage([(self.row,self.entry)])
        self.assertEqual(append.call_args.args[0]['status'],'qa_rejected')

    def test_incomplete_legacy_log_does_not_stop_candidate_scan(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'evidence.json').write_text('[]')
            (root/'log.jsonl').write_text('{"status":"qa_rejected"}\n')
            with patch.multiple(stage,ROOT=root,EVIDENCE=root/'evidence.json',LOG=root/'log.jsonl'), \
                 patch.object(stage,'published_sources',return_value={}), \
                 patch.object(stage,'recent_live_published',return_value=set()), \
                 patch.object(stage,'blocked_revisions',return_value=set()):
                self.assertEqual(stage.candidates(),[])


if __name__=='__main__':unittest.main()
