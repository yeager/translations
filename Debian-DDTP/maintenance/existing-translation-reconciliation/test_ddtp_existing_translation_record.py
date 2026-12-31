import json
import sqlite3
import unittest

from ddtp_offline_review import record_existing_translation


class ExistingTranslationRecordTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.execute('CREATE TABLE jobs(package,source,candidate,status,evidence,retry)')
        self.db.execute("INSERT INTO jobs VALUES('p','s','c','assistant_compared','{}',123)")

    def tearDown(self):
        self.db.close()

    def test_exact_signed_candidate_is_not_requeued(self):
        record_existing_translation(self.db, ('p','s','c'), {}, 42, 'already_published')
        state, raw, retry = self.db.execute('SELECT status,evidence,retry FROM jobs').fetchone()
        self.assertEqual((state, retry), ('signed_present', 0))
        self.assertEqual(json.loads(raw)['existing_translation_check']['description_id'], 42)

    def test_differing_live_text_requires_separate_review(self):
        record_existing_translation(self.db, ('p','s','c'), {}, 43, 'needs_check')
        state, raw = self.db.execute('SELECT status,evidence FROM jobs').fetchone()
        self.assertEqual(state, 'manual_required')
        self.assertEqual(json.loads(raw)['existing_translation_check']['result'], 'needs_check')

    def test_unknown_status_is_rejected(self):
        with self.assertRaises(ValueError):
            record_existing_translation(self.db, ('p','s','c'), {}, 44, 'unknown')


if __name__ == '__main__':
    unittest.main()
