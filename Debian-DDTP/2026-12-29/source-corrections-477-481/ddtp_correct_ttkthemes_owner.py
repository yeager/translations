#!/usr/bin/env python3
"""Prepare and apply the source-compared ttkthemes owner correction."""
import argparse
import fcntl
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import dc, correct_one, candidate_sha, sha, append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues

ROOT = Path(__file__).resolve().parent
BATCH = ROOT / 'DDTP-ttkthemes-owner-correction.json'
JOURNAL = ROOT / 'DDTP-ttkthemes-owner-correction.jsonl'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    with (ROOT / '.ddtp-ttkthemes-owner.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if not BATCH.exists():
            old = next(r for r in json.loads(
                (ROOT / 'DDTP-archive-yeager-reviewed-475.json').read_text())
                if r['package'] == 'python3-ttkthemes')
            row = dict(old, candidate_short='Teman för ttk-tilläggen till python3-tk',
                candidate_long=' Detta paket innehåller ett antal teman för ttk-tillägget till Tkinter,\n skapade av olika författare. ttkthemes stöder att egna teman skapas\n under körning utifrån statiska teman.\n .\n Detta paket tillhandahåller Python 3-versionen.',
                previous_sha256=candidate_sha(old), review_stage='yeager_local',
                review_note='Källjämförelse av assistenten. Paketnamnet ttkthemes och Python 3 bevaras. Grammatik och sammansättningar har rättats.')
            validate(row)
            if sha(row['original_short'], row['original_long']) != row['source_sha256']:
                raise ValueError('Source hash mismatch')
            if structure_issues(row['original_long'], row['candidate_long']):
                raise ValueError('Structure mismatch')
            write_json(BATCH, [row])
            subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), str(BATCH)],
                           cwd=ROOT, check=True, timeout=900)
        if not args.apply:
            print('Prepared', BATCH.name)
            return
        if JOURNAL.exists():
            raise ValueError('Prior attempt requires reconciliation')
        row = json.loads(BATCH.read_text())[0]
        qa = json.loads(BATCH.with_name(BATCH.stem + '-alla-granskningar.json').read_text())
        check = qa['rows'][0]
        validate(row)
        if (qa['batch_sha256'] != hashlib.sha256(BATCH.read_bytes()).hexdigest()
                or not check['all_five_reports_current'] or check['lint_errors']
                or check['candidate_sha256'] != candidate_sha(row)
                or check['source_sha256'] != row['source_sha256']
                or structure_issues(row['original_long'], row['candidate_long'])):
            raise ValueError('QA gate failed')
        dc._XDG = Path.home() / '.config/ddtp-translate/accounts/yeager'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise RuntimeError('Verified Yeager session required')
        base = dict(package=row['package'], source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row))
        append(JOURNAL, dict(base, status='attempt_started', timestamp=time.time()))
        try:
            result = correct_one(client, 'yeager', dict(row, translation_sha256=row['previous_sha256']),
                                 owner_edit=True)
            append(JOURNAL, dict(result, timestamp=time.time()))
            print(row['package'], result['status'], flush=True)
        except Exception as exc:
            append(JOURNAL, dict(base, status='needs_check', error=str(exc), timestamp=time.time()))
            raise

if __name__ == '__main__':
    main()
