#!/usr/bin/env python3
"""Compare exact ranked drafts in a separate local Malin-role pass. Never vote."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path

from ddtp_model_account_review import compare_group, compare, comparison_groups, segments
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_package_flags import blocked_revisions

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'DDTP-ranked-malin-local-comparisons.jsonl'


def load_batch(number):
    path = ROOT / f'DDTP-archive-yeager-reviewed-{number:03d}.json'
    report = json.loads(path.with_name(path.stem+'-alla-granskningar.json').read_text())
    if report['batch_sha256'] != hashlib.sha256(path.read_bytes()).hexdigest():
        raise ValueError('Batch QA hash differs')
    checks = {r['package']: r for r in report['rows']}
    rows = []
    held = blocked_revisions()
    for row in json.loads(path.read_text()):
        validate(row)
        key = (row['package'], row['source_sha256'], candidate_sha(row))
        check = checks.get(row['package'], {})
        if (key in held or sha(row['original_short'], row['original_long']) != key[1]
            or check.get('source_sha256') != key[1] or check.get('candidate_sha256') != key[2]
            or not check.get('all_five_reports_current') or check.get('lint_errors')
            or structure_issues(row['original_long'], row['candidate_long'])):
            continue
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', type=int, required=True)
    args = parser.parse_args()
    with (ROOT / '.ddtp-ranked-malin-local.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        history = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
        done = {(r['package'],r['source_sha256'],r['candidate_sha256']) for r in history}
        jobs = []
        for row in load_batch(args.batch):
            key = (row['package'],row['source_sha256'],candidate_sha(row))
            if key not in done:
                jobs.append((row.get('popcon_rank') or 2147483647, ('malin', *key), row))
        jobs.sort(key=lambda job: job[0])
        for group in comparison_groups(jobs):
            try:
                results = compare_group(group)
            except ValueError:
                results = {key: compare(row, 'malin') for _,key,row in group}
            for _, key, row in group:
                parts = results[key]
                if len(parts) != len(segments(row)):
                    raise ValueError('Incomplete segment coverage')
                record = dict(package=key[1], source_sha256=key[2], candidate_sha256=key[3],
                    batch=args.batch, role='malin', model='qwen3-local', method='local_model_source_comparison',
                    status='equivalent' if all(p['verdict']=='equivalent' for p in parts) else 'needs_check',
                    segments=parts, timestamp=time.time(), ddtss_vote=False)
                with LOG.open('a') as out:
                    out.write(json.dumps(record,ensure_ascii=False)+'\n')
                    out.flush()
                print(key[1], record['status'], flush=True)


if __name__ == '__main__':
    main()
