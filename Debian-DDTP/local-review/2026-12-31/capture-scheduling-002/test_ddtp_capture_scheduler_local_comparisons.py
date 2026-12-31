import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_capture_scheduler as scheduler


def _assert_hash_bound_complete_local_comparisons_free_capture(tmp_path):
    row = dict(package='example', original_short='Library', original_long='First.\n .\nSecond.',
               candidate_short='Bibliotek', candidate_long='Första.\n .\nAndra.')
    source = scheduler.sha(row['original_short'], row['original_long'])
    target = scheduler.candidate_sha(row)
    segments = [dict(index=i, verdict='equivalent', reason='Meaning matches') for i in range(3)]
    evidence = dict(snapshot=row, source_sha256=source, candidate_sha256=target,
                    qa=dict(package='example', source_sha256=source, candidate_sha256=target,
                            all_five_reports_current=True, lint_errors=[]),
                    method='two local model prompts', model='qwen3-local', ddtss_action=False,
                    first=segments, second=segments)
    db = sqlite3.connect(tmp_path / '.ddtp-live-semantic.sqlite3')
    db.execute('CREATE TABLE comparisons (version TEXT, verdict TEXT, evidence TEXT)')
    for bad in (dict(evidence, candidate_sha256='wrong'),
                dict(evidence, second=segments[:2]),
                dict(evidence, ddtss_action=True),
                dict(evidence, first=[dict(s, verdict='uncertain') for s in segments])):
        db.execute('INSERT INTO comparisons VALUES (?, ?, ?)',
                   ('live-source-comparison-v1', 'equivalent', json.dumps(bad)))
    db.commit()
    assert scheduler.locally_compared_revisions() == set()
    db.execute('INSERT INTO comparisons VALUES (?, ?, ?)',
               ('live-source-comparison-v1', 'equivalent', json.dumps(evidence)))
    db.commit()
    assert scheduler.locally_compared_revisions() == {('example', source, target)}
    db.close()


class CaptureSchedulerTests(unittest.TestCase):
    def test_batch_id_avoids_existing_review_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            provenance = root / 'provenance'
            provenance.mkdir()
            (provenance / 'live-candidates-b900000.json').touch()
            (root / 'DDTP-live-manual-review-b900014-qa-input.json').touch()
            (root / 'DDTP-live-manual-review-b900015.json').touch()
            self.assertEqual(scheduler.next_batch_id(root, provenance), 'b900016')

    def test_hash_bound_comparisons(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(scheduler, 'ROOT', Path(tmp)):
            _assert_hash_bound_complete_local_comparisons_free_capture(Path(tmp))


if __name__ == '__main__':
    unittest.main()
