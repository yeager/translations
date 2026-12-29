#!/usr/bin/env python3
"""Compare advisory header proposals locally. Never submits or votes."""
import fcntl
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import compare_draft_group, draft_groups

ROOT = Path(__file__).resolve().parent
INPUT = ROOT/'DDTP-header-repair-proposals.json'
PROVENANCE = ROOT/'DDTP-header-repair-provenance.json'
OUTPUT = ROOT/'DDTP-header-repair-comparisons.jsonl'

def main():
    with (ROOT/'.ddtp-header-advisory-compare.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        rows = json.loads(INPUT.read_text())
        provenance = {r['package']: r for r in json.loads(PROVENANCE.read_text())}
        done = set()
        if OUTPUT.exists():
            for line in OUTPUT.read_text().splitlines():
                r = json.loads(line)
                if r.get('status') in ('compared', 'needs_check'):
                    done.add((r['package'], r['source_sha256'], r['candidate_sha256']))
        jobs = []
        for row in rows:
            p = provenance[row['package']]
            key = (row['package'], row['source_sha256'], candidate_sha(row))
            if (sha(row['original_short'], row['original_long']) != key[1]
                    or p['source_sha256'] != key[1] or p['proposed_candidate_sha256'] != key[2]):
                raise ValueError('Proposal provenance mismatch: ' + row['package'])
            if key not in done:
                jobs.append((row, INPUT.name))
        for group in draft_groups(jobs):
            for result in compare_draft_group(group):
                # Store verdicts and hashes without copying the complete draft.
                result.pop('item', None)
                result.update(advisory_only=True, checked_at=time.time())
                with OUTPUT.open('a') as out:
                    out.write(json.dumps(result, ensure_ascii=False) + '\n')
                    out.flush()
                print(result['package'], result['status'], flush=True)

if __name__ == '__main__':
    main()
