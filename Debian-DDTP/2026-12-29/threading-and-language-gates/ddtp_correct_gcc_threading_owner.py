#!/usr/bin/env python3
"""Correct the Win32/POSIX threading terminology in two owner revisions."""
import argparse
import fcntl
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, correct_one, candidate_sha, append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues

ROOT = Path(__file__).resolve().parent
BATCH = ROOT / 'DDTP-gcc-threading-owner-correction.json'
JOURNAL = BATCH.with_suffix('.jsonl')
NAMES = ('gcc-mingw-w64-i686-win32', 'gcc-mingw-w64-x86-64-posix')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    with (ROOT / '.ddtp-gcc-threading-owner.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if not BATCH.exists():
            _, current = current_submitted_index(ROOT)
            rows = []
            for name in NAMES:
                old = current[name]
                if 'gängmodell' not in old['candidate_long']:
                    raise ValueError(name + ': expected wording changed')
                row = dict(old, candidate_short=old['candidate_short'].replace('C kompilator', 'C-kompilator'),
                    candidate_long=old['candidate_long'].replace('gängmodell', 'trådmodell'),
                    previous_sha256=candidate_sha(old), review_stage='yeager_local',
                    review_note='Källjämförelse av assistenten. Threading model betyder trådmodell.')
                validate(row)
                if structure_issues(row['original_long'], row['candidate_long']):
                    raise ValueError(name + ': structure changed')
                rows.append(row)
            write_json(BATCH, rows)
            subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), str(BATCH)],
                           cwd=ROOT, check=True, timeout=900)
        if not args.apply:
            print('Prepared', BATCH.name)
            return
        rows = json.loads(BATCH.read_text())
        qa = json.loads(BATCH.with_name(BATCH.stem + '-alla-granskningar.json').read_text())
        checks = {r['package']: r for r in qa['rows']}
        if qa['batch_sha256'] != hashlib.sha256(BATCH.read_bytes()).hexdigest():
            raise ValueError('Stale QA')
        for row in rows:
            check = checks[row['package']]
            validate(row)
            if (not check['all_five_reports_current'] or check['lint_errors']
                or check['source_sha256'] != row['source_sha256']
                or check['candidate_sha256'] != candidate_sha(row)
                or structure_issues(row['original_long'], row['candidate_long'])):
                raise ValueError('QA failed')
        history = ([json.loads(line) for line in JOURNAL.read_text().splitlines()]
                   if JOURNAL.exists() else [])
        latest = {r['package']: r for r in history}
        dc._XDG = Path.home() / '.config/ddtp-translate/accounts/yeager'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise RuntimeError('Verified Yeager session required')
        for row in rows:
            name = row['package']
            if name in latest:
                print(name, latest[name]['status'], flush=True)
                continue
            base = dict(package=name, source_sha256=row['source_sha256'],
                        candidate_sha256=candidate_sha(row))
            append(JOURNAL, dict(base, status='attempt_started', timestamp=time.time()))
            try:
                result = correct_one(client, 'yeager', dict(row, translation_sha256=row['previous_sha256']),
                                     owner_edit=True)
                append(JOURNAL, dict(result, timestamp=time.time()))
                print(name, result['status'], flush=True)
            except Exception as exc:
                append(JOURNAL, dict(base, status='needs_check', error=str(exc), timestamp=time.time()))
                print(name, 'needs_check', flush=True)
            time.sleep(15)

if __name__ == '__main__':
    main()
