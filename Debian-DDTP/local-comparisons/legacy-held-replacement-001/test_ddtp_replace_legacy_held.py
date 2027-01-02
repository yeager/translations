import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_replace_legacy_held import replace, previous_finding
from ddtp_bind_model_pending_review import digest


class LegacyHeldReplaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.qa, self.review, self.comparison = (root/'qa.json', root/'review.json', root/'author.json')
        for path in (self.qa, self.review, self.comparison):
            path.write_text('{}')
        self.old = dict(package='example', original_short='Source', original_long=' Source.',
                        candidate_short='Wrong', candidate_long=' Wrong.',
                        description_md5='abc', source_sha256=sha('Source', ' Source.'),
                        popcon_rank=1, live_source_checked=False)
        self.row = dict(self.old, candidate_short='Rätt', candidate_long=' Rätt.',
                        previous_candidate_sha256=candidate_sha(self.old))
        self.source = self.old['source_sha256']
        self.prior = self.row['previous_candidate_sha256']
        self.evidence = dict(status='local_assistant_compared', source_sha256=self.source,
                             candidate_sha256=self.prior, independent_account_review=False)
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,rank INTEGER,'
                        'release TEXT,item TEXT,status TEXT,evidence TEXT)')
        self.db.execute('INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?)',
                        ('example', self.source, self.prior, 1, 'old', json.dumps(self.old),
                         'needs_check', json.dumps(self.evidence)))
        self.db.commit()

    def run_replace(self, apply=True):
        with patch('ddtp_replace_legacy_held.previous_finding', return_value={'verdict': 'incorrect'}):
            return replace(self.db, [self.row], {'example': {'note': 'Independent check.'}},
                           self.qa, self.review, self.comparison, [], 'new', set(), apply=apply)

    def test_exact_replacement_and_no_replay(self):
        self.assertEqual(self.run_replace(False), [('example', 'would_replace')])
        self.assertEqual(self.db.execute('SELECT status FROM jobs').fetchone()[0], 'needs_check')
        self.assertEqual(self.run_replace(), [('example', 'replaced')])
        self.assertEqual(self.db.execute('SELECT status FROM jobs WHERE candidate=?',
                                         (self.prior,)).fetchone()[0], 'superseded')
        new = self.db.execute('SELECT status,item FROM jobs WHERE candidate=?',
                              (candidate_sha(self.row),)).fetchone()
        self.assertEqual(new[0], 'qa_pending')
        self.assertEqual(json.loads(new[1])['separate_local_review_report'], 'review.json')
        with self.assertRaises(ValueError):
            self.run_replace()

    def test_changed_or_live_old_row_rejected(self):
        for column, value in [('status', 'staged'),
                              ('item', json.dumps(dict(self.old, live_source_checked=True))),
                              ('evidence', json.dumps(dict(self.evidence, independent_account_review=True)))]:
            with self.subTest(column=column):
                original = self.db.execute(f'SELECT {column} FROM jobs').fetchone()[0]
                self.db.execute(f'UPDATE jobs SET {column}=?', (value,));self.db.commit()
                with self.assertRaises(ValueError):
                    self.run_replace()
                self.db.execute(f'UPDATE jobs SET {column}=?', (original,));self.db.commit()

    def test_published_rejected(self):
        with patch('ddtp_replace_legacy_held.previous_finding', return_value={'verdict': 'incorrect'}):
            with self.assertRaises(ValueError):
                replace(self.db, [self.row], {'example': {'note': 'Independent check.'}},
                        self.qa, self.review, self.comparison, [], 'new', {'abc'}, apply=True)

    def test_equivalent_predecessor_requires_exact_qa_warning(self):
        root = Path(self.tmp.name)
        old_batch = root/'DDTP-legacy-independent-004.json'
        old_batch.write_text(json.dumps([self.old]))
        old_qa = root/'DDTP-legacy-independent-004-alla-granskningar.json'
        warnings = [{'rule': 'inconsistent-capitalization', 'field': 'short'}]
        old_qa.write_text(json.dumps({'rows': [{'package': 'example',
            'source_sha256': self.source, 'candidate_sha256': self.prior,
            'lint_warnings': warnings}]}))
        old_review = root/'malin-independent-legacy-004.json'
        old_review.write_text(json.dumps({'batch': old_batch.name, 'batch_sha256': digest(old_batch),
            'qa_report': old_qa.name, 'qa_sha256': digest(old_qa)}))
        evidence = dict(self.evidence,
            separate_local_comparison={'method': 'separate_local_agent', 'report': old_review.name,
                'report_sha256': digest(old_review), 'passed': True,
                'independent_account_review': False},
            local_qa_hold={'report': old_qa.name, 'report_sha256': digest(old_qa),
                           'warnings': warnings})
        with patch('ddtp_replace_legacy_held.ROOT', root), \
             patch('ddtp_replace_legacy_held.verified_finding',
                   return_value={'verdict': 'equivalent'}):
            self.assertEqual(previous_finding(self.row, [old_review], self.old, evidence),
                             {'verdict': 'equivalent'})
            bad = dict(evidence, local_qa_hold=dict(evidence['local_qa_hold'], warnings=[]))
            with self.assertRaises(ValueError):
                previous_finding(self.row, [old_review], self.old, bad)


if __name__ == '__main__':
    unittest.main()
