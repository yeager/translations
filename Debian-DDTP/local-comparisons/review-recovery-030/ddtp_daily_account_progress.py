#!/usr/bin/env python3
"""Summarize locally recorded, verified DDTP review receipts per account."""
import datetime
import json
import math
import sqlite3
from pathlib import Path
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
ACCOUNTS = ('malin', 'axel', 'alma')
TARGET = 600


def summarize(root, now=None):
    now = now or datetime.datetime.now().astimezone()
    start = now.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    end = (now.replace(hour=0, minute=0, second=0, microsecond=0)
           + datetime.timedelta(days=1)).timestamp()
    paths = set(root.glob('DDTP-assistent-*-reviews-*.jsonl'))
    paths.update(root.glob('DDTP-correction-followups-*.jsonl'))
    paths.update(root.glob('DDTP-review-b*-corrections-malin.jsonl'))
    paths.update(root / name for name in (
        'DDTP-separate-malin-reviews.jsonl', 'DDTP-additional-reviews.jsonl',
        'DDTP-documented-malin-reviews.jsonl',
        'DDTP-live-evidence-malin.jsonl', 'DDTP-live-unchanged-malin.jsonl'))
    packages = {a: set() for a in ACCOUNTS}
    recent = {a: set() for a in ACCOUNTS}
    attested = {a: set() for a in ACCOUNTS}
    attested_recent = {a: set() for a in ACCOUNTS}
    assistant_checked = {a: set() for a in ACCOUNTS}
    for path in [root / 'DDTP-assistant-source-checks.jsonl',
                 root / 'DDTP-documented-malin-reviews.jsonl']:
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
                account = row.get('account')
                before, after = row.get('review_count_before'), row.get('review_count_after')
                stamp = float(row.get('timestamp', 0))
                verified = (row.get('status') == 'reviewed' and isinstance(before, int)
                            and isinstance(after, int) and after > before) or (
                                row.get('status') == 'published' and bool(row.get('description_id')))
                if (account in assistant_checked and row.get('review_method') == 'assistant_source_check'
                    and verified and start <= stamp <= now.timestamp() and stamp < end):
                    assistant_checked[account].add(row['package'])
                    if path.name == 'DDTP-documented-malin-reviews.jsonl':
                        packages[account].add(row['package'])
                        if now.timestamp() - 3600 <= stamp:
                            recent[account].add(row['package'])
            except (ValueError, TypeError, KeyError):
                continue
    journal = root / 'DDTP-attested-live-reviews.jsonl'
    if journal.exists():
        for line in journal.read_text().splitlines():
            try:
                row = json.loads(line)
                account = row.get('account')
                stamp = float(row.get('timestamp', 0))
                before, after = row.get('review_count_before'), row.get('review_count_after')
                verified = (row.get('status') == 'reviewed' and isinstance(before, int)
                            and isinstance(after, int) and after > before) or (
                                row.get('status') == 'published' and bool(row.get('description_id')))
                if (account not in attested or row.get('review_method') != 'self_attested_human'
                        or not row.get('packet_sha256') or not row.get('package') or not verified):
                    continue
                if start <= stamp <= now.timestamp() and stamp < end:
                    attested[account].add(row['package'])
                if now.timestamp() - 3600 <= stamp <= now.timestamp():
                    attested_recent[account].add(row['package'])
            except (ValueError, TypeError):
                continue
    for path in sorted(paths):
        if not path.exists():
            continue
        with path.open() as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                    account = row.get('account', 'malin' if 'malin' in path.name else None)
                    timestamp = float(row.get('timestamp', 0))
                    if account not in packages:
                        continue
                    status = row.get('status')
                    # Publication alone is insufficient evidence of this account's review.
                    before = row.get('review_count_before')
                    after = row.get('review_count_after')
                    verified = not row.get('verified_existing_review') and (
                        (status == 'reviewed' and isinstance(before, int)
                         and isinstance(after, int) and after > before)
                        or (status == 'published' and isinstance(before, int)
                            and bool(row.get('description_id'))))
                    if verified and row.get('package'):
                        if (row.get('review_method') in ('assistant_source_check',
                                'assistant_separate_source_review', 'assistant_additional_source_review',
                                'assistant_separate_source_comparison', 'local_model_source_comparison')
                                and start <= timestamp <= now.timestamp() and timestamp < end):
                            assistant_checked[account].add(row['package'])
                        if start <= timestamp < end and timestamp <= now.timestamp():
                            packages[account].add(row['package'])
                        if now.timestamp() - 3600 <= timestamp <= now.timestamp():
                            recent[account].add(row['package'])
                except (ValueError, TypeError):
                    continue
    for account in ACCOUNTS:
        packages[account].update(attested[account])
        recent[account].update(attested_recent[account])
    try:
        assignments = json.loads((root / 'DDTP-daily-review-queues.json').read_text())
        prepared = assignments.get('queued', {}) if assignments.get('date') == now.date().isoformat() else {}
    except (OSError, ValueError):
        prepared = {}
    # Separate local semantic passes from actual DDTSS review receipts.
    comparisons = {a: set() for a in ACCOUNTS}
    for path in (root/'DDTP-account-language-passes.jsonl',
                 root/'DDTP-postsave-malin-assistant-checks.jsonl'):
        if not path.exists():
            continue
        with path.open() as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                    account = row.get('account', row.get('account_session'))
                    stamp = row.get('compared_at', row.get('timestamp', 0))
                    parts = row.get('segments')
                    model_pass = (row.get('method') == 'local_model_source_comparison'
                                  and row.get('status') == 'passed' and bool(parts)
                                  and all(p.get('verdict') == 'equivalent' for p in parts))
                    manual_pass = (row.get('method') == 'assistant_manual_source_comparison'
                                   and row.get('status') == 'equivalent' and bool(row.get('note')))
                    if (account in comparisons and (model_pass or manual_pass)
                        and row.get('package') and row.get('source_sha256')
                        and row.get('candidate_sha256') and start <= stamp <= now.timestamp()
                        and stamp < end):
                        comparisons[account].add(row['package'])
                except (ValueError, TypeError, KeyError):
                    continue
    local_checks = {}
    try:
        with sqlite3.connect(f'file:{root / ".ddtp-daily-review-queues.sqlite3"}?mode=ro', uri=True) as db:
            for account, result, count in db.execute(
                    'SELECT account,result,count(*) FROM local_checks WHERE day=? GROUP BY account,result',
                    (now.date().isoformat(),)):
                local_checks.setdefault(account, {})[result] = count
    except sqlite3.Error:
        pass
    return {'date': now.date().isoformat(), 'updated_at': now.isoformat(),
            'metric': 'unique packages with new locally recorded review receipts; excludes existing reviews and unproven publication',
            'accounts': {a: {'reviewed': len(packages[a]), 'target': TARGET,
                             'locally_queued': prepared.get(a, 0),
                             'local_source_passed': len(comparisons[a]),
                             'local_checked': sum(local_checks.get(a, {}).values()),
                             'local_needs_check': local_checks.get(a, {}).get('needs_check', 0),
                             'assistant_source_checked': len(assistant_checked[a]),
                             'self_attested_reviewed': len(attested[a]),
                             'self_attested_last_hour': len(attested_recent[a]),
                             'self_attested_remaining': max(0, TARGET - len(attested[a])),
                             'remaining': max(0, TARGET - len(packages[a])),
                             'last_hour': len(recent[a]),
                             'required_per_hour': math.ceil(
                                 max(0, TARGET - len(packages[a])) /
                                 max((end-now.timestamp())/3600, 1/3600))}
                         for a in ACCOUNTS}}


if __name__ == '__main__':
    write_json(ROOT / 'DDTP-daily-account-progress.json', summarize(ROOT))
