import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_workbench_evidence as evidence
from ddtp_queue_correct_worker import sha
from ddtp_workbench_semantic_stage import draft, stage


class WorkbenchStageTests(unittest.TestCase):
    def test_revision_hold_does_not_block_a_corrected_candidate(self):
        from ddtp_workbench_semantic_stage import revision_blocked
        from ddtp_queue_correct_worker import candidate_sha
        row = dict(package='example', source_sha256='src',
                   candidate_short='Exempel', candidate_long=' En text.')
        blocked = {('example', 'src', candidate_sha(row))}
        self.assertTrue(revision_blocked(row, blocked))
        corrected = dict(row, candidate_long=' En annan text.')
        self.assertFalse(revision_blocked(corrected, blocked))

    def test_complete_records_ignores_only_unfinished_tail(self):
        from ddtp_workbench_semantic_stage import complete_records
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'log.jsonl'
            path.write_text('{"package":"one"}\n{"package":')
            self.assertEqual(list(complete_records(path)), [{'package':'one'}])
            path.write_text('invalid\n')
            with self.assertRaises(ValueError):
                list(complete_records(path))

    def test_staging_uses_its_own_lock(self):
        from ddtp_workbench_semantic_stage import flush_pending
        with tempfile.TemporaryDirectory() as tmp:
            with patch('ddtp_workbench_semantic_stage.ROOT', Path(tmp)), \
                 patch('ddtp_workbench_semantic_stage._flush_pending') as flush:
                flush_pending(object())
                flush.assert_called_once()

    def test_surface_error_cannot_be_staged_even_after_model_pass(self):
        row = dict(package='example', source_sha256='src', candidate_short='Exempel',
                   candidate_long='Filsystemanvändningskapsyler')
        with patch('ddtp_workbench_semantic_stage.flag') as hold:
            stage([(row, {})])
            hold.assert_called_once()

    def row(self):
        return dict(package='example', popcon_rank=1, description_id=12,
                    description_md5='abc', status='language_review', live_source_checked=True,
                    original_short='A simple editor', original_long='An editor for text.',
                    source_sha256=sha('A simple editor', 'An editor for text.'),
                    local_short='En enkel redigerare', local_paragraphs=['En redigerare för text.'])

    def test_requires_matching_live_source(self):
        row = self.row()
        row['original_long'] = 'Changed.'
        self.assertIsNone(draft(row))
        row = self.row()
        row['live_source_checked'] = False
        self.assertIsNone(draft(row))

    def test_ubuntu_only_draft_requires_provenance(self):
        row = self.row()
        row.pop('local_short')
        row.pop('local_paragraphs')
        row.update(ubuntu_short='En enkel redigerare',
                   ubuntu_paragraphs=['En redigerare för text.'])
        self.assertIsNone(draft(row, 'ubuntu'))
        row['ubuntu_sources'] = ['ddtp-ubuntu-main-sv.po']
        result = draft(row, 'ubuntu')
        self.assertIsNotNone(result)
        self.assertEqual(result['candidate_short'], row['ubuntu_short'])
        self.assertEqual(result['draft_variant'], 'ubuntu')
        row['live_source_checked'] = False
        self.assertIsNone(draft(row, 'ubuntu'))

    def test_exact_source_hold_blocks_draft(self):
        row = self.row()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / 'DDTP-source-holds.json').write_text(json.dumps({
                row['package']: dict(source_sha256=row['source_sha256'], reason='Source error')
            }))
            with patch('ddtp_workbench_semantic_stage.ROOT', path):
                self.assertIsNone(draft(row))
                row['source_sha256'] = 'another revision'
                from ddtp_workbench_semantic_stage import source_held
                self.assertFalse(source_held(row))

    def test_incomplete_model_comparison_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'log.jsonl'
            row = dict(package='example', source_sha256='src', candidate_sha256='dst',
                       status='compared', model='qwen3-local', protocol='yeager-malin-source-v1',
                       compared_at=5, first=[dict(index=0, verdict='equivalent', reason='ok')],
                       second=[dict(index=0, verdict='uncertain', reason='unclear')])
            path.write_text(json.dumps(row)+'\n')
            key = dict(package='example', source_sha256='src', candidate_sha256='dst',
                       compared_at=5, review_note='Local model comparison')
            with patch.object(evidence, 'LOG', path):
                evidence.passed_comparisons.cache_clear()
                self.assertFalse(evidence.has_model_comparison(key))
                row['second'][0]['verdict'] = 'equivalent'
                path.write_text(json.dumps(row)+'\n')
                evidence.passed_comparisons.cache_clear()
                self.assertTrue(evidence.has_model_comparison(key))
                self.assertFalse(evidence.has_model_comparison(dict(key, candidate_sha256='changed')))
            evidence.passed_comparisons.cache_clear()


if __name__ == '__main__':
    unittest.main()
