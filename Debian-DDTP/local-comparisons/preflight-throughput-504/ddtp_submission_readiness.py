"""Require both revision-bound language comparisons before a new submission."""
from ddtp_account_language_pass import account_pass, load_passes
from ddtp_queue_correct_worker import candidate_sha
from functools import lru_cache
import json
import re
from pathlib import Path

EVIDENCE = Path(__file__).with_name('DDTP-separate-language-reviews.json')
WORKBENCH = Path(__file__).with_name('DDTP-workbench-semantic-results.jsonl')


@lru_cache(maxsize=2)
def _compared_workbench(path, modified, size):
    """Read actual two-pass evidence, never infer it from a staged label."""
    from ddtp_queue_correct_worker import sha
    valid = set()
    with path.open() as stream:
        for line in stream:
            try:
                record = json.loads(line)
                item = record['item']
                key = (item['package'], item['source_sha256'], candidate_sha(item))
                if (record.get('status') != 'compared'
                    or record.get('protocol') != 'yeager-malin-source-v1'
                    or record.get('model') != 'qwen3-local'
                    or key != tuple(record.get(k) for k in
                                    ('package', 'source_sha256', 'candidate_sha256'))
                    or sha(item['original_short'], item['original_long']) != key[1]
                    or not isinstance(record.get('compared_at'), (int, float))):
                    continue
                count = 2 + len(re.findall(r'\n[ \t]*\.[ \t]*\n', item['original_long'].strip()))
                def complete(pass_rows):
                    return (isinstance(pass_rows, list) and len(pass_rows) == count
                            and all(s.get('index') == i and s.get('verdict') == 'equivalent'
                                    and isinstance(s.get('reason'), str) and s['reason'].strip()
                                    for i, s in enumerate(pass_rows)))
                if complete(record.get('first')) and complete(record.get('second')):
                    valid.add(key)
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
    return valid


def compared_workbench(row):
    try:
        stat = WORKBENCH.stat()
        return (row['package'], row['source_sha256'], candidate_sha(row)) in _compared_workbench(
            WORKBENCH, stat.st_mtime_ns, stat.st_size)
    except (OSError, KeyError, ValueError):
        return False


@lru_cache(maxsize=2)
def _manual_comparisons(mtime_ns):
    rows = json.loads(EVIDENCE.read_text())
    return {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
            for r in rows if r.get('review_method') == 'local_assistant_source_comparison'
            and r.get('review_note') and r.get('batch')}


def locally_compared(row):
    try:
        return (row['package'], row['source_sha256'], candidate_sha(row)) in _manual_comparisons(
            EVIDENCE.stat().st_mtime_ns)
    except (OSError, ValueError, KeyError):
        return False


@lru_cache(maxsize=2)
def _staged_evidence(path, db_stamp, wal_stamp):
    """Load staged evidence once per database revision for large queue scans."""
    import sqlite3
    from contextlib import closing
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as db:
        return {(p, s, c): evidence for p, s, c, evidence in db.execute(
            "SELECT package, source, candidate, evidence FROM jobs WHERE status='staged'")}


def _file_stamp(path):
    try:
        stat = path.stat()
        return stat.st_mtime_ns, stat.st_size
    except FileNotFoundError:
        return None


def offline_compared(row):
    """Accept only exact staged revisions with complete local model comparisons."""
    import sqlite3
    path = Path(__file__).with_name('.ddtp-offline-review') / 'queue.sqlite3'
    try:
        stamp = _file_stamp(path)
        if stamp is None:
            return False
        key = (row['package'], row['source_sha256'], candidate_sha(row))
        found = _staged_evidence(path, stamp, _file_stamp(Path(str(path)+'-wal'))).get(key)
        if not found:
            return False
        entry = json.loads(found)
        from ddtp_workbench_semantic_stage import comparison_metadata
        return (entry.get('status') == 'compared'
                and (entry.get('package'), entry.get('source_sha256'), entry.get('candidate_sha256')) == key
                and comparison_metadata(entry)['second_pass_checked'])
    except (sqlite3.Error, OSError, ValueError, KeyError, TypeError):
        return False


def ready(row, passes):
    digest = candidate_sha(row)
    # This permits an explicitly source-compared author draft only. It never
    # authorizes a DDTSS review or contributes to the human review chain.
    if locally_compared(row) or compared_workbench(row) or offline_compared(row):
        return True
    return all(account_pass(passes, account, row, digest) for account in ('axel', 'alma'))


def ready_rows(rows, passes=None):
    if passes is None:
        passes = load_passes()
    return [row for row in rows if ready(row, passes)]
