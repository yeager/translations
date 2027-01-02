import unittest
from unittest.mock import patch
from pathlib import Path

import ddtp_malin_model_worker as worker


class SelectionRefreshTest(unittest.TestCase):
    def superseded(self, records, rows):
        with patch.object(worker, 'current_submitted_index', return_value=(records, rows)), \
             patch.object(worker, 'candidate_sha', side_effect=lambda r: r['candidate']):
            return worker.selection_superseded(Path('.'), 'pkg', 'source', 'old', 123)

    def test_exact_selection_remains_subject_to_live_guard(self):
        self.assertFalse(self.superseded({'pkg': {'description_id': 123}},
                                         {'pkg': {'source_sha256': 'source', 'candidate': 'old'}}))

    def test_changed_candidate_or_source_defers(self):
        for row in ({'source_sha256': 'source', 'candidate': 'new'},
                    {'source_sha256': 'new', 'candidate': 'old'}):
            with self.subTest(row=row):
                self.assertTrue(self.superseded({'pkg': {'description_id': 123}}, {'pkg': row}))

    def test_missing_or_changed_description_defers(self):
        row = {'source_sha256': 'source', 'candidate': 'old'}
        self.assertTrue(self.superseded({}, {}))
        self.assertTrue(self.superseded({'pkg': {'description_id': 456}}, {'pkg': row}))


if __name__ == '__main__':
    unittest.main()
