import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_signed_qa_triage import (collect, collect_warnings, annotate_saved_corrections,
                                  annotate_reviewed_unavailable)


class SignedTriageTests(unittest.TestCase):
    def test_warning_queue_requires_current_revision_and_exact_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång')
            batch = root/'DDTP-signed-qa-inventory-000.json'
            batch.write_text(json.dumps([row]))
            report = dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                linter_revision='current', rows=[dict(package='example',
                    source_sha256=sha('Short','Long'), candidate_sha256=candidate_sha(row),
                    lint_warnings=[dict(rule='typo',field='short'),
                                   dict(rule='inconsistent-punctuation',field='short')])])
            (root/'DDTP-signed-qa-inventory-000-alla-granskningar.json').write_text(json.dumps(report))
            self.assertEqual(collect_warnings(root, {'example': 1}, 'old'), [])
            result = collect_warnings(root, {'example': 1}, 'current')
            self.assertEqual(result[0]['warnings'], [dict(rule='typo',field='short')])
            batch.write_text('[]')
            self.assertEqual(collect_warnings(root, {}, 'current'), [])

    def test_warning_review_requires_exact_release_and_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root/'release'
            folder.mkdir()
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång')
            batch = folder/'DDTP-signed-qa-inventory-000.json'
            batch.write_text(json.dumps([row]))
            digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
            report = folder/'DDTP-signed-qa-inventory-000-alla-granskningar.json'
            report.write_text(json.dumps(dict(batch_sha256=digest(batch), linter_revision='rev',
                rows=[dict(package='example', source_sha256=sha('Short','Long'),
                           candidate_sha256=candidate_sha(row), lint_warnings=[dict(rule='typo')])])))
            proof = dict(release_sha256='release', linter_revision='rev',
                scope='local semantic review of signed source and candidate; no DDTSS action',
                rows=[dict(package='example', source_sha256=sha('Short','Long'),
                    candidate_sha256=candidate_sha(row), batch=batch.name, batch_sha256=digest(batch),
                    report=report.name, qa_sha256=digest(report), verdict='equivalent', note='Verified')])
            (root/'DDTP-signed-warning-review-001.json').write_text(json.dumps(proof))
            self.assertEqual(collect_warnings(folder, {}, 'rev', root)[0]['status'],
                             'flagged_fields_reviewed_locally')
            report.write_text(report.read_text()+' ')
            self.assertEqual(collect_warnings(folder, {}, 'rev', root)[0]['status'],
                             'advisory_review_needed')

    def test_unavailable_review_requires_exact_predecessor_and_verified_proof(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', source_sha256='source', signed_previous_sha256='old',
                       release_sha256='release', candidate_short='Kort', candidate_long='Text')
            batch = root/'DDTP-signed-qa-fixes-564.json'
            batch.write_text(json.dumps([row]))
            event = dict(package='example', batch=batch.name, status='source_unavailable')
            (root/'DDTP-signed-correction-queue.jsonl').write_text(json.dumps(event)+'\n')
            finding = dict(package='example', source_sha256='source', candidate_sha256='old',
                           release_sha256='release', status='requires_source_review')
            with patch('ddtp_submit_signed_corrections.signed_previous', return_value=None):
                annotate_reviewed_unavailable([finding], root)
                self.assertEqual(finding['status'], 'requires_source_review')
            with patch('ddtp_submit_signed_corrections.signed_previous', return_value={'package':'example'}):
                annotate_reviewed_unavailable([finding], root)
                self.assertEqual(finding['status'], 'source_compared_submission_held')
                self.assertEqual(finding['submission_status'], 'source_unavailable')

    def test_public_assessment_is_bound_to_source_and_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            assessment = dict(package='example', state='public_source_equivalent',
                              description_id=123, source_sha256='source',
                              previous_sha256='old', assessment='Compared with source')
            (root/'DDTP-signed-qa-fixes-003-live-check.json').write_text(json.dumps([assessment]))
            matching = dict(package='example', source_sha256='source', candidate_sha256='old',
                            status='requires_source_review')
            different = dict(matching, candidate_sha256='new')
            annotate_saved_corrections([matching, different], root)
            self.assertEqual(matching['status'], 'public_source_equivalent')
            self.assertEqual(different['status'], 'requires_source_review')

    def test_verified_paragraph_receipt_must_match_previous_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång',
                       source_sha256=sha('Short', 'Long'), previous_sha256='previous')
            batch = root / 'DDTP-signed-paragraph-corrections-001.json'
            batch.write_text(json.dumps([row]))
            report = dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                          rows=[dict(package='example', all_five_reports_current=True,
                                     source_sha256=row['source_sha256'],
                                     candidate_sha256=candidate_sha(row), lint_errors=[])])
            batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(report))
            receipt = dict(package='example', status='saved_verified', description_id=123,
                           source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row))
            batch.with_suffix('.jsonl').write_text(json.dumps(receipt)+'\n')
            finding = dict(package='example', source_sha256=row['source_sha256'],
                           candidate_sha256='previous', status='requires_source_review')
            annotate_saved_corrections([finding], root)
            self.assertEqual(finding['status'], 'live_correction_saved')
            finding = dict(finding, candidate_sha256='different', status='requires_source_review')
            annotate_saved_corrections([finding], root)
            self.assertEqual(finding['status'], 'requires_source_review')

    def test_live_snapshot_is_bound_to_qa_and_previous_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång',
                       source_sha256=sha('Short', 'Long'))
            batch = root/'DDTP-signed-qa-live-readback-004.json'
            batch.write_text(json.dumps([row]))
            digest = hashlib.sha256(batch.read_bytes()).hexdigest()
            report = dict(batch_sha256=digest, rows=[dict(package='example',
                source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
                all_five_reports_current=True, lint_errors=[])])
            batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(report))
            receipt = dict(package='example', state='live_source_equivalent', description_id=123,
                source_sha256=row['source_sha256'], previous_sha256='old',
                live_candidate_sha256=candidate_sha(row), snapshot_sha256=digest,
                assessment='Source compared')
            batch.with_name(batch.stem+'-receipt.json').write_text(json.dumps(receipt))
            finding = dict(package='example', source_sha256=row['source_sha256'],
                           candidate_sha256='old', status='requires_source_review')
            annotate_saved_corrections([finding], root)
            self.assertEqual(finding['status'], 'live_source_equivalent')
            batch.write_text(json.dumps([dict(row, candidate_long='Ändrad')]))
            finding['status'] = 'requires_source_review'
            annotate_saved_corrections([finding], root)
            self.assertEqual(finding['status'], 'requires_source_review')

    def test_held_proposal_never_marks_publication(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            row=dict(package='example',candidate_short='Kort',candidate_long='Text',
                     source_sha256='source',signed_previous_sha256='old')
            batch=root/'DDTP-signed-qa-fixes-015.json'
            batch.write_text(json.dumps([row]))
            digest=hashlib.sha256(batch.read_bytes()).hexdigest()
            qa=dict(batch_sha256=digest,rows=[dict(package='example',source_sha256='source',
                candidate_sha256=candidate_sha(row),all_five_reports_current=True,lint_errors=[])])
            batch.with_name(batch.stem+'-alla-granskningar.json').write_text(json.dumps(qa))
            pre=dict(package='example',source_sha256='source',previous_sha256='old',
                     proposed_sha256=candidate_sha(row),batch_sha256=digest,
                     state='source_unavailable',read_only=True,checked_at=1)
            (root/'DDTP-imagick-preflight-105.json').write_text(json.dumps(pre))
            finding=dict(package='example',source_sha256='source',candidate_sha256='old',
                         status='requires_source_review')
            annotate_saved_corrections([finding],root)
            self.assertEqual(finding['status'],'source_compared_submission_held')
            batch.write_text('[]')
            finding['status']='requires_source_review'
            annotate_saved_corrections([finding],root)
            self.assertEqual(finding['status'],'requires_source_review')

    def test_pending_reconciliation_requires_exact_snapshot_and_owner(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            row=dict(package='example', original_short='Short', original_long='Long',
                candidate_short='Kort', candidate_long='Lång', source_sha256=sha('Short','Long'),
                signed_previous_sha256='old', release_sha256='release')
            snapshot=root/'snapshot.json'
            snapshot.write_text(json.dumps([row]))
            digest=hashlib.sha256(snapshot.read_bytes()).hexdigest()
            report=dict(batch_sha256=digest,rows=[dict(package='example',
                source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
                all_five_reports_current=True,lint_errors=[])])
            (root/'snapshot-alla-granskningar.json').write_text(json.dumps(report))
            receipt=dict(package='example',state='pending_source_equivalent',read_only=True,
                owner='yeager',source_sha256=row['source_sha256'],previous_sha256='old',
                live_candidate_sha256=candidate_sha(row),snapshot=snapshot.name,
                snapshot_sha256=digest,checked_at=1,assessment='Compared source')
            path=root/'DDTP-signed-pending-reconciliation-001.json'
            path.write_text(json.dumps(receipt))
            finding=dict(package='example',source_sha256=row['source_sha256'],
                candidate_sha256='old',release_sha256='release',status='requires_source_review')
            annotate_saved_corrections([finding],root)
            self.assertEqual(finding['status'],'pending_source_equivalent')
            finding['status']='requires_source_review'
            path.write_text(json.dumps(dict(receipt,owner='other')))
            annotate_saved_corrections([finding],root)
            self.assertEqual(finding['status'],'requires_source_review')

    def test_only_hash_bound_errors_are_indexed(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            row = dict(package='example', original_short='Short', original_long='Long',
                       candidate_short='Kort', candidate_long='Lång', description_md5='abc')
            batch = folder / 'DDTP-signed-qa-inventory-000.json'
            batch.write_text(json.dumps([row]))
            report = folder / 'DDTP-signed-qa-inventory-000-alla-granskningar.json'
            data = dict(batch_sha256=hashlib.sha256(batch.read_bytes()).hexdigest(),
                        rows=[dict(package='example', source_sha256=sha('Short', 'Long'),
                                   candidate_sha256=candidate_sha(row),
                                   lint_errors=[dict(rule='ddtp-paragraph-count')])])
            report.write_text(json.dumps(data))
            self.assertEqual(len(collect(folder)), 1)
            batch.write_text(json.dumps([dict(row, candidate_long='Ändrad')]))
            self.assertEqual(collect(folder), [])


if __name__ == '__main__':
    unittest.main()
