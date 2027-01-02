import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_bind_offline_direct_selected as binder
from ddtp_offline_review import connect
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import comparison_metadata


class DirectSelectedTests(unittest.TestCase):
    def test_scoped_023_fragment_requires_exact_revision(self):
        proof = binder.ROOT / 'malin-independent-offline-assistant-current-selected-023.json'
        report = json.loads(proof.read_text())
        rows = json.loads((binder.ROOT / report['batch']).read_text())
        qa = json.loads((binder.ROOT / report['qa_report']).read_text())
        name = 'libspice-client-glib-2.0-8'
        row = next(r for r in rows if r['package'] == name)
        check = next(r for r in qa['rows'] if r['package'] == name)
        self.assertTrue(binder.scoped_023_warning(row, check, proof))
        self.assertFalse(binder.scoped_023_warning(dict(row, candidate_short='changed'), check, proof))
        self.assertFalse(binder.scoped_023_warning(row, dict(check, lint_warnings=[]), proof))

    def test_scoped_022_warnings_require_exact_revision_and_rules(self):
        proof = binder.ROOT / 'malin-independent-offline-assistant-current-selected-022.json'
        report = json.loads(proof.read_text())
        rows = json.loads((binder.ROOT / report['batch']).read_text())
        qa = json.loads((binder.ROOT / report['qa_report']).read_text())
        for name in ('libkdb5-10t64', 'libtimezonemap-data', 'libc6-dbg'):
            row = next(r for r in rows if r['package'] == name)
            check = next(r for r in qa['rows'] if r['package'] == name)
            self.assertTrue(binder.scoped_022_warning(row, check, proof))
            self.assertFalse(binder.scoped_022_warning(dict(row, candidate_short='changed'), check, proof))
            self.assertFalse(binder.scoped_022_warning(row, dict(check, lint_warnings=[]), proof))

    def test_scoped_punctuation_requires_exact_revision(self):
        proof = binder.ROOT / 'malin-independent-offline-assistant-current-selected-021.json'
        report = json.loads(proof.read_text())
        rows = json.loads((binder.ROOT / report['batch']).read_text())
        qa = json.loads((binder.ROOT / report['qa_report']).read_text())
        row = next(r for r in rows if r['package'] == 'android-libbase')
        check = next(r for r in qa['rows'] if r['package'] == 'android-libbase')
        self.assertTrue(binder.scoped_punctuation(row, check, proof))
        changed = dict(row, candidate_long=row['candidate_long'] + ' Changed.')
        self.assertFalse(binder.scoped_punctuation(changed, check, proof))
        self.assertFalse(binder.scoped_punctuation(row, dict(check, lint_warnings=[]), proof))

    def test_later_source_hold_does_not_block_other_rows(self):
        path = next(p for p in binder.REPORTS if p.name.endswith('selected-003.json'))
        with patch.object(binder, 'source_held', side_effect=lambda r: r['package'] == 'libdrm2'):
            names = {row['package'] for row, *_ in binder.selected(path, self.signed)}
        self.assertNotIn('libdrm2', names)
        self.assertIn('libgomp1', names)

    @classmethod
    def setUpClass(cls):
        cls.signed = binder.signed_sources()

    def test_selected_proofs_are_exact_and_warning_scoped(self):
        found = [entry for path in binder.REPORTS[:4] for entry in binder.selected(path, self.signed)]
        self.assertEqual(len(found), 13)
        self.assertEqual({row['package'] for row, *_ in found},
                         {'libseccomp2', 'libtinfo6', 'libjson-c5', 'libffi8', 'libcrypt1',
                          'libacl1', 'libsystemd0', 'libmount1', 'libatomic1'})
        crypt = next(entry for entry in found if entry[0]['package'] == 'libcrypt1'
                     and entry[3] == binder.REPORTS[2])
        self.assertEqual(crypt[1]['warning_verdict'], 'literal_false_positive')

    def test_restricted_batch_path(self):
        proof = json.loads(binder.REPORTS[0].read_text())
        proof['batch'] = '../other.json'
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fake.json'
            path.write_text(json.dumps(proof))
            with self.assertRaisesRegex(ValueError, 'Unrestricted batch path'):
                binder.selected(path, self.signed)

    def test_selected_003_excludes_rejected_revisions(self):
        path = next(p for p in binder.REPORTS if p.name.endswith('selected-003.json'))
        names = {row['package'] for row, *_ in binder.selected(path, self.signed)}
        self.assertEqual(names, {'libssl3t64', 'libdrm2', 'libgomp1'})

    def test_stale_review_hash_rejected(self):
        proof = json.loads(binder.REPORTS[0].read_text())
        proof['qa_sha256'] = '0' * 64
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fake.json'
            path.write_text(json.dumps(proof))
            with self.assertRaisesRegex(ValueError, 'Stale or incomplete'):
                binder.selected(path, self.signed)

    def test_exact_cas_preserves_model_evidence_and_blocks_other_candidate(self):
        entries = [entry for path in binder.REPORTS[:4] for entry in binder.selected(path, self.signed)]
        source = connect()
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,item TEXT,evidence TEXT,status TEXT)')
        try:
            for row, _, _, _ in entries:
                rec = source.execute('SELECT item,evidence,status FROM jobs '
                                     'WHERE package=? AND source=? AND candidate=?',
                                     (row['package'], row['source_sha256'], candidate_sha(row))).fetchone()
                if rec:
                    item = json.loads(rec[0])
                    for field in ('separate_local_review_report', 'separate_local_review_sha256',
                                  'separate_local_review_note', 'separate_local_review_qa_report',
                                  'separate_local_review_qa_sha256'):
                        item.pop(field, None)
                    db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?)',
                               (row['package'], row['source_sha256'], candidate_sha(row),
                                json.dumps(item), rec[1], rec[2]))
            db.commit()
            old = db.execute("SELECT evidence FROM jobs WHERE package='libseccomp2'").fetchone()[0]
            old_meta = comparison_metadata(json.loads(old))
            actions = binder.bind(db, entries, apply=True)
            self.assertEqual(sum(action == 'bound' for _, action in actions), 9)
            self.assertEqual(sum(action == 'blocked_candidate_changed' for _, action in actions), 4)
            new = db.execute("SELECT item,evidence,status FROM jobs WHERE package='libseccomp2'").fetchone()
            self.assertEqual(new[1], old)
            self.assertEqual(comparison_metadata(json.loads(new[1])), old_meta)
            self.assertEqual(new[2], 'assistant_compared')
            self.assertEqual(json.loads(new[0])['separate_local_review_report'],
                             binder.REPORTS[0].name)
            self.assertNotIn('independent_account_review', json.loads(new[0]))
            repeated = binder.bind(db, entries, apply=True)
            self.assertEqual(sum(action == 'preserved:bound' for _, action in repeated), 9)
        finally:
            source.close()
            db.close()


if __name__ == '__main__':
    unittest.main()
