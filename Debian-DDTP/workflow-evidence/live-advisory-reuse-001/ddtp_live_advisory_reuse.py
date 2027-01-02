"""Reuse exact, complete local comparisons for live-snapshot advisory QA only."""
import hashlib
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from ddtp_model_account_review import segments, unsupported_script
from ddtp_queue_correct_worker import candidate_sha, sha

TEXT_FIELDS = ('original_short', 'original_long', 'candidate_short', 'candidate_long')


def _identity(row):
    return (row['package'], sha(row['original_short'], row['original_long']), candidate_sha(row))


def _complete(row, parts):
    pairs = segments(row)
    return bool(pairs and isinstance(parts, list) and len(parts) == len(pairs)
                and all(isinstance(p, dict) and p.get('index') == i
                        and p.get('verdict') == 'equivalent'
                        and isinstance(p.get('reason'), str) and p['reason'].strip()
                        and not unsupported_script(p['reason'], *pairs[i])
                        for i, p in enumerate(parts)))


def build_index(root, live_db):
    """Read immutable exact evidence; contradictory findings prevent reuse."""
    from ddtp_workbench_semantic_stage import comparison_metadata, complete_records
    root = Path(root)
    index, blocked = {}, set()

    def add(entry, origin, live=False):
        try:
            row = entry['snapshot' if live else 'item']
            key = _identity(row)
            if (key != (entry['package'], entry['source_sha256'], entry['candidate_sha256'])
                    or row.get('source_sha256', key[1]) != key[1]):
                return
            status = entry.get('verdict' if live else 'status')
            if status == 'needs_check':
                blocked.add(key)
                return
            if entry.get('model') != 'qwen3-local':
                return
            if live:
                complete = (status == 'equivalent' and isinstance(entry.get('checked_at'), (int, float))
                            and _complete(row, entry.get('first'))
                            and _complete(row, entry.get('second')))
            else:
                complete = (status == 'compared'
                            and entry.get('protocol') == 'yeager-malin-source-v1'
                            and isinstance(entry.get('compared_at'), (int, float))
                            and comparison_metadata(entry)['second_pass_checked'])
            if not complete:
                return
            digest = hashlib.sha256(json.dumps(entry, sort_keys=True, ensure_ascii=False)
                                    .encode()).hexdigest()
            index.setdefault(key, []).append((row, entry, origin, digest))
        except (KeyError, TypeError, ValueError):
            return

    try:
        path = root / 'DDTP-workbench-semantic-results.jsonl'
        if path.exists():
            for entry in complete_records(path):
                add(entry, path.name)
        path = root / '.ddtp-offline-review/queue.sqlite3'
        if path.exists():
            with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True)) as db:
                for (raw,) in db.execute('SELECT evidence FROM jobs WHERE evidence IS NOT NULL'):
                    try:
                        add(json.loads(raw), '.ddtp-offline-review/queue.sqlite3')
                    except (ValueError, TypeError):
                        continue
        for package, raw in live_db.execute('SELECT package,evidence FROM comparisons'):
            try:
                entry = json.loads(raw)
                if entry.get('package', package) == package:
                    add(dict(entry, package=package), '.ddtp-live-semantic.sqlite3', live=True)
            except (ValueError, TypeError):
                continue
    except (OSError, sqlite3.Error, ValueError):
        # A partial index cannot rule out conflicting evidence.
        return {}
    return {key: values for key, values in index.items() if key not in blocked}


def reuse(row, index):
    """Return local evidence for identical text and package, never account approval."""
    key = _identity(row)
    if row.get('source_sha256', key[1]) != key[1]:
        return None
    for old, entry, origin, digest in index.get(key, ()):
        if all(old.get(field) == row.get(field) for field in TEXT_FIELDS):
            return dict(first=entry['first'], second=entry['second'],
                        reused_from=dict(origin=origin, evidence_sha256=digest,
                            compared_at=entry.get('compared_at', entry.get('checked_at'))),
                        independent_account_review=False)
    return None
