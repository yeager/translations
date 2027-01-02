#!/usr/bin/env python3
"""Refresh incomplete QA for pending reviewed batches without submitting."""
import fcntl
import json
import subprocess
import sys
import time
from pathlib import Path

from ddtp_account_language_pass import load_passes
from ddtp_batch_paths import archive_batches
from ddtp_batch_qa import batch_checks, qa_row_ready
from ddtp_package_flags import load_batch_rows
from ddtp_popcon_rank import package_rank
from ddtp_revision_selection import already_done, obsolete, replacements
from ddtp_submission_readiness import ready

ROOT = Path(__file__).resolve().parent
STATE = ROOT / '.ddtp-pending-qa-repair.json'


def main():
    with (ROOT / '.ddtp-pending-qa-repair.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        now = time.time()
        state = json.loads(STATE.read_text()) if STATE.exists() else {}
        latest = {}
        with (ROOT / 'DDTP-archive-yeager-submissions.jsonl').open() as journal:
            for line in journal:
                row = json.loads(line)
                latest[row['package']] = row
        manifest, passes = replacements(), load_passes()
        candidates = []
        for batch in archive_batches(ROOT):
            if now - batch.stat().st_mtime < 600 or state.get(batch.name, 0) > now:
                continue
            checks = batch_checks(batch)
            for row in load_batch_rows(batch):
                check = checks.get(row['package'])
                # Real lint errors require a text correction, not a rerun.
                if check and check.get('lint_errors'):
                    continue
                if (not obsolete(row, batch.name, manifest)
                    and not already_done(row, latest, manifest)
                    and ready(row, passes)
                    and not qa_row_ready(row, check)):
                    candidates.append((package_rank(row), batch))
        if not candidates:
            print('No pending incomplete QA', flush=True)
            return
        _, batch = min(candidates)
        print('Refreshing QA', batch.name, flush=True)
        try:
            result = subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'),
                                     str(batch), '--reuse'], cwd=ROOT, timeout=3600)
            code = result.returncode
        except subprocess.TimeoutExpired:
            code = 1
        if not code:
            refreshed = batch_checks(batch)
            if any(not qa_row_ready(row, refreshed.get(row['package']))
                   for row in load_batch_rows(batch)
                   if not refreshed.get(row['package'], {}).get('lint_errors')):
                print('QA still incomplete; deferring batch', batch.name, flush=True)
                code = 1
        # A persistent tool failure should leave room for other batches.
        state[batch.name] = time.time() + (21600 if code else 1800)
        temporary = STATE.with_suffix('.tmp')
        temporary.write_text(json.dumps({k: v for k, v in state.items() if v > now}) + '\n')
        temporary.replace(STATE)
        if code:
            raise SystemExit(code)


if __name__ == '__main__':
    main()
