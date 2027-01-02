import json
import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

from unittest.mock import patch

from ddtp_bind_model_pending_review import bind, current_signed
from ddtp_queue_correct_worker import candidate_sha, sha


class ModelPendingBindingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.qa = root/'batch-alla-granskningar.json'
        self.review = root/'malin.json'
        self.comparison = root/'author.json'
        self.qa.write_text('{}')
        self.review.write_text(json.dumps({'rows': [{'package': 'example', 'note': 'Independent check.'}]}))
        self.comparison.write_text('{}')
        self.row = dict(package='example', description_md5='abc', original_short='English',
                        original_long=' English long.', candidate_short='Svenska',
                        candidate_long=' Svensk lång.', source_sha256=sha('English', ' English long.'))
        self.release = 'signed-release'
        self.item = dict(self.row, signed_release_sha256=self.release,
                         structured_list_source_bound=True, live_source_checked=False)
        self.evidence = {'qa_report': self.qa.name, 'format_checked': True,
                         'semantic_review_pending': True}
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,item TEXT,'
                        'evidence TEXT,release TEXT,status TEXT)')
        self.db.execute('INSERT INTO jobs VALUES (?,?,?,?,?,?,?)',
                        ('example', self.row['source_sha256'], candidate_sha(self.row),
                         json.dumps(self.item), json.dumps(self.evidence),
                         self.release, 'model_pending'))
        self.db.commit()
        self.findings = {'example': {'note': 'Independent check.'}}

    def run_bind(self, apply=True):
        return bind(self.db, [self.row], self.findings, self.qa, self.review,
                    self.comparison, self.release, apply=apply)

    def test_exact_row_bound_and_dry_run_unchanged(self):
        self.assertEqual(self.run_bind(False), [('example', 'would_bind')])
        before = self.db.execute('SELECT item FROM jobs').fetchone()[0]
        self.assertNotIn('local_comparison_report', json.loads(before))
        self.assertEqual(self.run_bind(), [('example', 'bound')])
        item = json.loads(self.db.execute('SELECT item FROM jobs').fetchone()[0])
        self.assertEqual(item['local_comparison_report'], 'author.json')
        self.assertEqual(item['separate_local_review_report'], 'malin.json')
        with self.assertRaises(ValueError):
            self.run_bind()

    def test_stale_item_or_evidence_rejected(self):
        for column, value in [('item', dict(self.item, candidate_short='Ändrad')),
                              ('evidence', dict(self.evidence, claimed=True))]:
            with self.subTest(column=column):
                original = self.db.execute(f'SELECT {column} FROM jobs').fetchone()[0]
                self.db.execute(f'UPDATE jobs SET {column}=?', (json.dumps(value),))
                self.db.commit()
                with self.assertRaises(ValueError):
                    self.run_bind()
                self.db.execute(f'UPDATE jobs SET {column}=?', (original,))
                self.db.commit()

    def test_status_and_release_preserved(self):
        for column, value in [('status', 'local_compared'), ('release', 'old-release')]:
            with self.subTest(column=column):
                old = self.db.execute(f'SELECT {column} FROM jobs').fetchone()[0]
                self.db.execute(f'UPDATE jobs SET {column}=?', (value,))
                self.db.commit()
                if column == 'status':
                    self.assertEqual(self.run_bind(), [('example', 'preserved:local_compared')])
                else:
                    with self.assertRaises(ValueError):
                        self.run_bind()
                self.db.execute(f'UPDATE jobs SET {column}=?', (old,))
                self.db.commit()

    def test_signed_source_exactness(self):
        short, long = self.row['original_short'], self.row['original_long']
        md5 = hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()
        row = dict(self.row, description_md5=md5)
        batch = Path(self.tmp.name)/'signed.json'
        batch.write_text(json.dumps([row]))
        records = [(md5, 'example', ['Description-en: '+short, long])]
        with patch('ddtp_bind_model_pending_review.descriptions', side_effect=[records, []]):
            current_signed(batch, self.release)
        with patch('ddtp_bind_model_pending_review.descriptions', side_effect=[[(md5, 'example',
                     ['Description-en: '+short, ' Changed.'])], []]):
            with self.assertRaises(ValueError):
                current_signed(batch, self.release)


if __name__ == '__main__':
    unittest.main()
