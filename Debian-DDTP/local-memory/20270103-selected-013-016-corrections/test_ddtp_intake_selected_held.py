import unittest
import sqlite3
from unittest.mock import patch

import ddtp_intake_selected_held as intake
from ddtp_offline_review import connect
from ddtp_import_compared_drafts import import_compared
from ddtp_queue_correct_worker import candidate_sha


class SelectedHeldIntakeTests(unittest.TestCase):
    def preapply_copy(self):
        source = connect()
        memory = sqlite3.connect(':memory:')
        source.backup(memory)
        source.close()
        signed = intake.signed_sources()
        for number in (13, 14, 15):
            for row in intake.checked(number, signed, set()):
                name, revision, previous = (row['package'], row['source_sha256'],
                                            row['previous_candidate_sha256'])
                memory.execute('DELETE FROM jobs WHERE package=? AND source=? AND candidate=?',
                               (name, revision, candidate_sha(row)))
                memory.execute("UPDATE jobs SET status='assistant_compared' WHERE package=? AND source=? AND candidate=?",
                               (name, revision, previous))
        memory.commit()
        return memory

    def test_exact_current_english_and_independent_proof(self):
        db = connect()
        try:
            actions = intake.plan(db)
        finally:
            db.close()
        self.assertEqual(len(actions), 10)
        self.assertTrue(all(action['action'] in ('replace', 'already_present') for action in actions))

    def test_stale_qa_or_review_rejected(self):
        signed = intake.signed_sources()
        original_digest = intake.digest
        batch = intake.paths(13)[0]
        with patch.object(intake, 'digest', side_effect=lambda path: '0' * 64 if path == batch else original_digest(path)):
            with self.assertRaisesRegex(ValueError, 'Stale or incomplete'):
                intake.checked(13, signed, set())

    def test_wrong_source_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Selected row changed'):
            intake.checked(13, set(), set())

    def test_cas_changed_blocks_apply(self):
        db = self.preapply_copy()
        try:
            actions = intake.plan(db, (13,))
            row = actions[0]['item']
            tampered = dict(row, previous_candidate_sha256='0' * 64)
            action = dict(actions[0], item=tampered)
            with self.assertRaisesRegex(ValueError, 'CAS changed'):
                intake.apply(db, [action])
            self.assertEqual(db.execute('SELECT status FROM jobs WHERE package=? AND source=? AND candidate=?',
                                        (row['package'], row['source_sha256'], row['previous_candidate_sha256'])).fetchone()[0],
                             'assistant_compared')
        finally:
            db.close()

    def test_exact_local_import_in_memory_copy(self):
        memory = self.preapply_copy()
        try:
            actions = intake.plan(memory)
            intake.apply(memory, actions)
            index = {}
            for action in actions:
                row = action['item']
                index.setdefault(row['package'], set()).add(row['description_md5'])
            self.assertGreaterEqual(import_compared(memory, index, limit=100, only_bound=True), 10)
            for action in actions:
                row = action['item']
                status = memory.execute('SELECT status FROM jobs WHERE package=? AND source=? AND candidate=?',
                                        (row['package'], row['source_sha256'], candidate_sha(row))).fetchone()[0]
                self.assertEqual(status, 'assistant_compared')
        finally:
            memory.close()


if __name__ == '__main__':
    unittest.main()
