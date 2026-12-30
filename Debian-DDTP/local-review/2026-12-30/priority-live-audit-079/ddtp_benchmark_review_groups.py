#!/usr/bin/env python3
"""Measure local review grouping on already audited public text, without voting."""
import json
import time
from pathlib import Path

from ddtp_model_account_review import compare_group, comparison_groups
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent


def main():
    names = ['libsqlite3-0', 'libzstd1', 'liblz4-1', 'libxxhash0', 'libgmp10']
    records = {r['package']: r for r in map(json.loads,
               (ROOT / 'DDTP-live-public-text-audit.jsonl').read_text().splitlines())}
    jobs = []
    for rank, name in enumerate(names):
        r = records[name]
        row = dict(r, candidate_short=r['public_short'], candidate_long=r['public_long'])
        jobs.append((rank, ('axel', name, row['source_sha256'], candidate_sha(row)), row))
    results = []
    for size, chars in ((3, 3600), (5, 6000)):
        groups = comparison_groups(jobs, max_rows=size, max_chars=chars)
        start = time.monotonic()
        verdicts = {}
        try:
            for group in groups:
                verdicts.update(compare_group(group))
            result = dict(max_rows=size, max_chars=chars, groups=len(groups),
                          seconds=round(time.monotonic()-start, 2),
                          verdicts={key[1]: [p['verdict'] for p in parts]
                                    for key, parts in verdicts.items()})
        except (OSError, ValueError, KeyError, TypeError) as exc:
            result = dict(max_rows=size, max_chars=chars, groups=len(groups),
                          seconds=round(time.monotonic()-start, 2), error=str(exc)[:160])
        results.append(result)
        print(json.dumps(result), flush=True)
    (ROOT / 'DDTP-review-group-benchmark.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
