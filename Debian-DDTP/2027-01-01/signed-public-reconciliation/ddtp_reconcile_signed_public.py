#!/usr/bin/env python3
"""Reconcile uncertain signed corrections using read-only exact public checks."""
import argparse
import csv
import fcntl
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, append

ROOT = Path(__file__).resolve().parent
QUEUE = ROOT / 'DDTP-signed-correction-queue.jsonl'
AUDIT = ROOT / 'DDTP-signed-public-reconciliation.jsonl'


def lines(path):
    return [json.loads(l) for l in path.read_text().split('\n')[:-1] if l.strip()] if path.exists() else []


def batch_bytes(name):
    if not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', name):
        raise ValueError('Invalid batch')
    return (ROOT / name).read_bytes()


def reconcile(limit=2, package=None, batch=None):
    if not 1 <= limit <= 10:
        raise ValueError('limit must be 1..10')
    with (ROOT / '.ddtp-signed-correction-queue.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        latest = {r['package']: r for r in lines(QUEUE)}
        checked = {(r['package'], r['batch'], r['batch_sha256']): r for r in lines(AUDIT)}
        if package:
            if not batch:
                raise ValueError('Explicit package requires batch')
            candidates = [(package, batch)]
        else:
            with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
                ranks = {r['paket']: int(r['popcon_rank']) for r in csv.DictReader(stream, delimiter='\t')}
            candidates = [(n, r['batch']) for n, r in sorted(latest.items(),
                key=lambda pair: ranks.get(pair[0], 10**9))
                if r.get('status') in ('needs_check', 'pending_elsewhere', 'public_text_changed')
                and time.time() - checked.get((n, r['batch'], hashlib.sha256(
                    batch_bytes(r['batch'])).hexdigest()), {}).get('checked_at', 0) > 86400]
        for name, batch_name in candidates[:limit]:
            raw = batch_bytes(batch_name)
            row = next(r for r in json.loads(raw) if r['package'] == name)
            try:
                result = subprocess.run([sys.executable, str(ROOT / 'ddtp_submit_signed_corrections.py'),
                    '--batch', batch_name, '--package', name], cwd=ROOT, capture_output=True,
                    text=True, timeout=300)
                exact = result.returncode == 0 and result.stdout.strip() == 'Already public ' + name
            except (subprocess.TimeoutExpired, OSError):
                exact = False
            audit = dict(package=name, batch=batch_name, batch_sha256=hashlib.sha256(raw).hexdigest(),
                source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
                public_exact=exact, checked_at=time.time(), read_only=True,
                status='public_equivalent' if exact else 'unresolved')
            append(AUDIT, audit)
            if exact and latest.get(name, {}).get('batch') == batch_name:
                append(QUEUE, dict(package=name, batch=batch_name, status='public_equivalent',
                    timestamp=audit['checked_at'], evidence=AUDIT.name,
                    source_sha256=audit['source_sha256'], candidate_sha256=audit['candidate_sha256']))
            print(name, audit['status'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=2)
    parser.add_argument('--package')
    parser.add_argument('--batch')
    args = parser.parse_args()
    reconcile(args.limit, args.package, args.batch)
