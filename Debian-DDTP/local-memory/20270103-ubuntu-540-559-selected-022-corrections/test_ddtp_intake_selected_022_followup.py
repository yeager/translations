import json
import sqlite3
import unittest
from unittest.mock import patch

import ddtp_intake_selected_022_followup as intake


class Selected022FollowupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        prior = json.loads((intake.ROOT / intake.PRIOR).read_text())
        cls.old_rows = json.loads((intake.ROOT / prior['batch']).read_text())
        cls.signed = {(r['package'], r['description_md5'], r['original_short'], r['original_long'])
                      for r in cls.old_rows if r['package'] in intake.VERDICTS}
        cls.pairs = intake.verified(cls.signed)

    def test_exact_bound_promotion_evidence(self):
        self.assertEqual(len(self.pairs), 3)
        for previous, item in self.pairs:
            source, candidate = item['source_sha256'], intake.candidate_sha(item)
            self.assertTrue(intake.local_evidence(item, source, candidate))
            self.assertTrue(intake.bound_separate_review(item, source, candidate))
            self.assertFalse(item['live_source_checked'])

    def test_missing_signed_source_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Correction evidence mismatch'):
            intake.verified(set())

    def test_stale_review_rejected(self):
        real_digest = intake.digest
        review = intake.ROOT / intake.REVIEW
        with patch.object(intake, 'digest', side_effect=lambda p: '0' * 64 if p == review else real_digest(p)):
            with self.assertRaises(ValueError):
                intake.verified(self.signed)

    def test_stale_prior_stunnel_review_rejected(self):
        real_digest = intake.digest
        prior = intake.ROOT / 'malin-independent-selected-022-stunnel4-corrected-001.json'
        with patch.object(intake, 'digest', side_effect=lambda p: '0' * 64 if p == prior else real_digest(p)):
            with self.assertRaisesRegex(ValueError, 'Stale prior stunnel review'):
                intake.verified(self.signed)

    def test_review_verdict_is_required(self):
        real_finding = intake.verified_finding
        def changed(filename, *args):
            result = real_finding(filename, *args)
            if filename == intake.REVIEW and result:
                return dict(result, verdict='uncertain')
            return result
        with patch.object(intake, 'verified_finding', side_effect=changed):
            with self.assertRaisesRegex(ValueError, 'Correction evidence mismatch'):
                intake.verified(self.signed)

    def test_plan_is_read_only_and_blocks_competing_revision(self):
        db = sqlite3.connect(':memory:')
        try:
            db.execute('CREATE TABLE jobs(package,source,candidate,item,evidence,status)')
            for old, item in self.pairs:
                source, candidate = item['source_sha256'], intake.candidate_sha(old)
                evidence = dict(source_sha256=source, candidate_sha256=candidate,
                                status='local_assistant_compared', independent_account_review=False)
                db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?)',
                           (old['package'], source, candidate, json.dumps(old), json.dumps(evidence), 'assistant_compared'))
            changes = db.total_changes
            self.assertEqual([a['action'] for a in intake.plan(db, self.pairs)], ['would_replace'] * 3)
            self.assertEqual(db.total_changes, changes)
            name = self.pairs[0][0]['package']
            db.execute("UPDATE jobs SET status='staged' WHERE package=?", (name,))
            actions = intake.plan(db, self.pairs)
            self.assertEqual(actions[0]['action'], 'blocked_competing_or_changed')
            self.assertTrue(all(a['action'] == 'would_replace' for a in actions[1:]))
        finally:
            db.close()

    def make_queue(self):
        db = sqlite3.connect(':memory:')
        db.execute("""CREATE TABLE jobs(package,source,candidate,rank,release,item,status,evidence,
                    retry,PRIMARY KEY(package,source,candidate))""")
        for old, item in self.pairs:
            source, candidate = item['source_sha256'], intake.candidate_sha(old)
            evidence = dict(source_sha256=source, candidate_sha256=candidate,
                            status='local_assistant_compared', independent_account_review=False)
            db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)',
                       (old['package'], source, candidate, old['popcon_rank'], 'old',
                        json.dumps(old), 'assistant_compared', json.dumps(evidence), 0))
        db.commit()
        return db

    def test_apply_cas_on_memory_queue_only(self):
        db = self.make_queue()
        try:
            with patch.object(intake, 'verify_indexes'), patch.object(intake, 'digest', return_value='release'), \
                 patch.object(intake, 'verified', return_value=self.pairs) as verify:
                actions = intake.apply(db, self.signed, 'release')
                self.assertEqual([x['action'] for x in actions], ['replaced'] * 3)
                verify.assert_called_once_with(self.signed)
                self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='qa_pending'").fetchone()[0], 3)
                self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='superseded'").fetchone()[0], 3)
                again = intake.apply(db, self.signed, 'release')
                self.assertEqual([x['action'] for x in again], ['already_present'] * 3)
        finally:
            db.close()

    def test_apply_rejects_changed_release_and_proof(self):
        db = self.make_queue()
        try:
            with patch.object(intake, 'verify_indexes'), patch.object(intake, 'digest', return_value='changed'):
                with self.assertRaisesRegex(ValueError, 'Signed release changed'):
                    intake.apply(db, self.signed, 'release')
            with patch.object(intake, 'verify_indexes'), patch.object(intake, 'digest', return_value='release'), \
                 patch.object(intake, 'verified', side_effect=ValueError('stale proof')):
                with self.assertRaisesRegex(ValueError, 'stale proof'):
                    intake.apply(db, self.signed, 'release')
            self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='assistant_compared'").fetchone()[0], 3)
            self.assertFalse(db.in_transaction)
        finally:
            db.close()

    def test_apply_rolls_back_on_insert_failure(self):
        db = self.make_queue()
        try:
            db.execute("""CREATE TRIGGER reject_insert BEFORE INSERT ON jobs
                          BEGIN SELECT RAISE(ABORT, 'test failure'); END""")
            with patch.object(intake, 'verify_indexes'), patch.object(intake, 'digest', return_value='release'), \
                 patch.object(intake, 'verified', return_value=self.pairs):
                with self.assertRaises(sqlite3.IntegrityError):
                    intake.apply(db, self.signed, 'release')
            self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='assistant_compared'").fetchone()[0], 3)
            self.assertEqual(db.execute("SELECT count(*) FROM jobs WHERE status='superseded'").fetchone()[0], 0)
        finally:
            db.close()


if __name__ == '__main__':
    unittest.main()
