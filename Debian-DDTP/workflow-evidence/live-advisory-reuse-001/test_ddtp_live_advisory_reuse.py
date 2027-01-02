import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from ddtp_live_advisory_reuse import build_index, reuse
from ddtp_queue_correct_worker import candidate_sha, sha


def example():
    row = dict(package='example', original_short='A library',
               original_long=' A description.', candidate_short='Ett bibliotek',
               candidate_long=' En beskrivning.')
    row['source_sha256'] = sha(row['original_short'], row['original_long'])
    parts = [dict(index=i, verdict='equivalent', reason='Meaning matches') for i in range(2)]
    entry = dict(package=row['package'], source_sha256=row['source_sha256'],
                 candidate_sha256=candidate_sha(row), item=row, status='compared',
                 model='qwen3-local', protocol='yeager-malin-source-v1',
                 compared_at=123, first=parts, second=parts)
    return row, entry


class LiveAdvisoryReuseTests(unittest.TestCase):
    def test_exact_complete_local_evidence_only(self):
        row, entry = example()
        with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(':memory:')) as live:
            live.execute('CREATE TABLE comparisons(package,evidence)')
            path = Path(tmp) / 'DDTP-workbench-semantic-results.jsonl'
            path.write_text(json.dumps(entry)+'\n')
            index = build_index(Path(tmp), live)
            found = reuse(row, index)
            self.assertIsNotNone(found)
            self.assertFalse(found['independent_account_review'])
            self.assertEqual(found['reused_from']['compared_at'], 123)
            self.assertIsNone(reuse(dict(row, candidate_short='Annat bibliotek'), index))
            self.assertIsNone(reuse(dict(row, package='other'), index))
            self.assertIsNone(reuse(dict(row, source_sha256='wrong'), index))

    def test_incomplete_or_conflicting_evidence_is_not_reused(self):
        row, entry = example()
        with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(':memory:')) as live:
            live.execute('CREATE TABLE comparisons(package,evidence)')
            path = Path(tmp) / 'DDTP-workbench-semantic-results.jsonl'
            path.write_text(json.dumps(dict(entry, second=[]))+'\n')
            self.assertIsNone(reuse(row, build_index(Path(tmp), live)))
            path.write_text(json.dumps(entry)+'\n')
            conflict = dict(package=row['package'], snapshot=row,
                source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
                verdict='needs_check')
            live.execute('INSERT INTO comparisons VALUES (?,?)', (row['package'], json.dumps(conflict)))
            self.assertIsNone(reuse(row, build_index(Path(tmp), live)))

    def test_previous_live_comparison_requires_both_passes(self):
        row, entry = example()
        live_entry = dict(snapshot=row, source_sha256=row['source_sha256'],
            candidate_sha256=candidate_sha(row), verdict='equivalent', checked_at=123,
            model='qwen3-local', first=entry['first'], second=entry['second'])
        with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(':memory:')) as live:
            live.execute('CREATE TABLE comparisons(package,evidence)')
            live.execute('INSERT INTO comparisons VALUES (?,?)', (row['package'], json.dumps(live_entry)))
            self.assertIsNotNone(reuse(row, build_index(Path(tmp), live)))
            live.execute('DELETE FROM comparisons')
            live_entry['second'] = []
            live.execute('INSERT INTO comparisons VALUES (?,?)', (row['package'], json.dumps(live_entry)))
            self.assertIsNone(reuse(row, build_index(Path(tmp), live)))


if __name__ == '__main__':
    unittest.main()
