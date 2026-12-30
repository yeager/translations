#!/usr/bin/env python3
"""Advance saved signed-source corrections through the existing review workers."""
import argparse
import fcntl
import json
import subprocess
import sys
import time
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent


def receipts():
    result = []
    for name in ('DDTP-signed-force-submissions.jsonl', 'DDTP-documented-malin-reviews.jsonl',
                 'DDTP-assistent-ordered-reviews-001.jsonl'):
        path = ROOT / name
        if path.exists():
            result.extend(json.loads(line) for line in path.read_text().splitlines() if line.strip())
    return result


def confirmed(records, row, account, status):
    return any(r.get('package') == row['package']
               and r.get('source_sha256') == row['source_sha256']
               and r.get('candidate_sha256') == candidate_sha(row)
               and r.get('account') == account and r.get('status') == status
               for r in records)


def run_worker(account, package, phase=None):
    if account == 'malin':
        cmd = [sys.executable, '-u', 'ddtp_malin_model_worker.py', '--package', package, '--limit', '1']
    else:
        cmd = [sys.executable, '-u', 'ddtp_ordered_model_worker.py', '--account', account,
               '--package', package, '--phase', phase, '--limit', '1']
    return subprocess.run(cmd, cwd=ROOT, check=False).returncode == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', default='DDTP-signed-qa-fixes-014.json')
    args = parser.parse_args()
    import re
    if not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', args.batch):
        parser.error('Invalid batch')
    with (ROOT / '.ddtp-follow-signed-review-chain.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        rows = json.loads((ROOT / args.batch).read_text())
        for row in rows:
            name = row['package']
            history = receipts()
            if not confirmed(history, row, 'yeager', 'saved_verified'):
                continue
            for account, previous, status in (('malin', 'yeager', 'saved_verified'),
                                               ('axel', 'malin', 'reviewed'),
                                               ('alma', 'axel', 'reviewed')):
                if confirmed(history, row, 'alma', 'published'):
                    break
                expected = 'published' if account == 'alma' else 'reviewed'
                if confirmed(history, row, account, expected):
                    continue
                if not confirmed(history, row, previous, status):
                    break
                phases = (None,) if account == 'malin' else ('compare', 'apply')
                for phase in phases:
                    if not run_worker(account, name, phase):
                        break
                history = receipts()
                if not confirmed(history, row, account, expected):
                    print(name, account, 'deferred', flush=True)
                    break
                print(name, account, expected, flush=True)


if __name__ == '__main__':
    main()
