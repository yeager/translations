import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_import_agent_reviews import bound_separate_review
from ddtp_import_compared_drafts import digest, import_compared, TOOLS
from ddtp_queue_correct_worker import sha, candidate_sha


class BoundSeparateImportTests(unittest.TestCase):
    def fixture(self, root):
        row = dict(package='example', original_short='Example',
                   original_long=' Description.', candidate_short='Exempel',
                   candidate_long=' Beskrivning.')
        source = row['source_sha256'] = sha(row['original_short'], row['original_long'])
        candidate = candidate_sha(row)
        row['description_md5'] = hashlib.md5(
            (row['original_short']+'\n'+row['original_long']+'\n').encode()).hexdigest()
        batch = root/'batch.json'
        batch.write_text(json.dumps([row]))
        qa = root/'batch-alla-granskningar.json'
        qa.write_text(json.dumps(dict(batch_sha256=digest(batch), rows=[dict(
            package='example', source_sha256=source, candidate_sha256=candidate,
            all_five_reports_current=True, tools_current=dict.fromkeys(TOOLS, True),
            lint_errors=[], lint_warnings=[])])))
        common = dict(batch='batch.json', batch_sha256=digest(batch),
                      qa_sha256=digest(qa), signed_source_verified=True)
        comparison = root/'comparison.json'
        comparison.write_text(json.dumps(dict(common, timestamp=123, rows=[dict(
            package='example', source_sha256=source, candidate_sha256=candidate,
            finding='semantically_equivalent', note='Meaning retained.')])) )
        review = root/'malin-independent-1.json'
        review.write_text(json.dumps(dict(common, qa_report=qa.name,
            reviewer='separate-agent-malin-role',
            scope='local only; no DDTSS account votes or publication asserted',
            rows=[dict(package='example', source_sha256=source,
                       candidate_sha256=candidate, verdict='equivalent',
                       note='Meaning retained.')])))
        row.update(local_comparison_report=comparison.name,
                   local_comparison_sha256=digest(comparison),
                   separate_local_review_report=review.name,
                   separate_local_review_sha256=digest(review),
                   separate_local_review_note='Meaning retained.')
        return row, source, candidate, review, qa

    def test_exact_review_and_qa_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row, source, candidate, review, qa = self.fixture(root)
            result = bound_separate_review(row, source, candidate, root)
            self.assertTrue(result['passed'])
            self.assertFalse(result['independent_account_review'])
            self.assertIsNone(bound_separate_review(dict(row, candidate_short='Annat'), source, candidate, root))
            self.assertIsNone(bound_separate_review(dict(row, separate_local_review_note='Changed'), source, candidate, root))
            self.assertIsNone(bound_separate_review(dict(row, separate_local_review_report='../review.json'), source, candidate, root))
            qa.write_text('{}')
            self.assertIsNone(bound_separate_review(row, source, candidate, root))

    def test_stale_review_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row, source, candidate, review, _ = self.fixture(root)
            review.write_text(review.read_text()+' ')
            self.assertIsNone(bound_separate_review(row, source, candidate, root))

    def test_independent_prose_may_differ_but_must_be_substantive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row, source, candidate, _, _ = self.fixture(root)
            comparison = root/'comparison.json'
            data = json.loads(comparison.read_text())
            data['rows'][0]['note'] = 'Author checked the source clauses and list.'
            comparison.write_text(json.dumps(data))
            row['local_comparison_sha256'] = digest(comparison)
            self.assertTrue(bound_separate_review(row, source, candidate, root)['passed'])
            data['rows'][0]['note'] = ''
            comparison.write_text(json.dumps(data))
            row['local_comparison_sha256'] = digest(comparison)
            self.assertIsNone(bound_separate_review(row, source, candidate, root))

    def test_import_only_pending_and_preserves_later_states(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row, source, candidate, _, _ = self.fixture(root)
            db = sqlite3.connect(':memory:')
            self.addCleanup(db.close)
            db.execute('create table jobs(package,source,candidate,item,status,evidence,retry,rank)')
            db.execute('insert into jobs values (?,?,?,?,?,?,?,?)',
                       ('example', source, candidate, json.dumps(row), 'model_pending', '{}', 0, 1))
            from ddtp_import_compared_drafts import local_evidence
            from ddtp_import_agent_reviews import bound_separate_review
            with patch('ddtp_import_compared_drafts.local_evidence',
                       side_effect=lambda r,s,c: local_evidence(r,s,c,root)), \
                 patch('ddtp_import_agent_reviews.bound_separate_review',
                       side_effect=lambda r,s,c: bound_separate_review(r,s,c,root)):
                self.assertEqual(import_compared(db, {'example': {row['description_md5']}}), 1)
            status, evidence = db.execute('select status,evidence from jobs').fetchone()
            self.assertEqual(status, 'assistant_compared')
            from ddtp_workbench_semantic_stage import comparison_metadata
            from ddtp_agent_review_evidence import verified_pass
            with patch('ddtp_agent_review_evidence.verified_pass',
                       side_effect=lambda entry: verified_pass(entry, root)):
                self.assertTrue(comparison_metadata(json.loads(evidence))['second_pass_checked'])
            self.assertEqual(import_compared(db, {'example': {row['description_md5']}}), 0)
