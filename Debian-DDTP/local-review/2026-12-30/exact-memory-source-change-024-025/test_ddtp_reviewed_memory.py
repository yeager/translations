import json
from pathlib import Path
import tempfile
import unittest

from ddtp_reviewed_memory import build_memory, lookup, suggest
from ddtp_send_parallel import digest


class ReviewedMemoryTests(unittest.TestCase):
    def test_exact_matches_and_conflicts(self):
        row = dict(package='example', original_short='A tool', original_long='A paragraph',
                   candidate_short='Ett verktyg', candidate_long='Ett stycke',
                   language_checked=True, second_pass_checked=True, live_source_checked=True,
                   source_sha256=digest('A tool', 'A paragraph'))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'batch.json'
            path.write_text(json.dumps([row]))
            memory = build_memory([path])
            self.assertEqual(lookup(memory, 'paragraph', 'A  paragraph')['text'], 'Ett stycke')
            self.assertIsNone(lookup(memory, 'paragraph', 'A paragraph.'))
            self.assertIsNone(lookup(memory, 'short', 'A paragraph'))
            path.write_text(json.dumps([row, dict(row, candidate_long='Ett annat stycke')]))
            self.assertIsNone(lookup(build_memory([path]), 'paragraph', 'A paragraph'))

    def test_archive_requires_exact_separate_comparison(self):
        from ddtp_queue_correct_worker import candidate_sha
        row=dict(package='example', original_short='A tool', original_long='A paragraph',
                 candidate_short='Ett verktyg', candidate_long='Ett stycke',
                 language_checked=True, second_pass_checked=True, live_source_checked=True,
                 source_sha256=digest('A tool','A paragraph'))
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'DDTP-archive-yeager-reviewed-999.json'
            path.write_text(json.dumps([row]))
            self.assertFalse(build_memory([path]))
            key=(row['package'],row['source_sha256'],candidate_sha(row))
            self.assertIsNotNone(lookup(build_memory([path],{key}),'short','A tool'))
            self.assertFalse(build_memory([path],{('example','old','old')}))

    def test_stale_evidence_is_excluded(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'batch.json'
            path.write_text(json.dumps([dict(original_short='A', original_long='B',
                candidate_short='C', candidate_long='D', source_sha256='stale',
                language_checked=True, second_pass_checked=True, live_source_checked=True)]))
            self.assertFalse(build_memory([path]))



class AssistantEvidenceTests(unittest.TestCase):
    def test_only_exact_source_compared_qa_is_reusable(self):
        import hashlib
        from ddtp_reviewed_memory import reviewed_archive_identities
        from ddtp_queue_correct_worker import candidate_sha
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            row=dict(package='example',original_short='A tool',original_long='A paragraph',
                     candidate_short='Ett verktyg',candidate_long='Ett stycke',
                     source_sha256=digest('A tool','A paragraph'))
            batch=root/'DDTP-archive-yeager-reviewed-999.json'
            batch.write_text(json.dumps([row]))
            key=dict(package='example',source_sha256=row['source_sha256'],
                     candidate_sha256=candidate_sha(row))
            evidence=dict(key,review_method='local_assistant_source_comparison',
                          review_note='Compared source',compared_at=1,batch=batch.name)
            (root/'DDTP-separate-language-reviews.json').write_text(json.dumps([evidence]))
            report=dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                        rows=[dict(key,all_five_reports_current=True,lint_errors=[])])
            rp=batch.with_name(batch.stem+'-alla-granskningar.json')
            rp.write_text(json.dumps(report))
            identity=('example',row['source_sha256'],candidate_sha(row))
            self.assertIn(identity,reviewed_archive_identities(root))
            report['rows'][0]['candidate_sha256']='stale'
            rp.write_text(json.dumps(report))
            self.assertNotIn(identity,reviewed_archive_identities(root))

if __name__ == '__main__':
    unittest.main()
