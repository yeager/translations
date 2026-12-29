#!/usr/bin/env python3
"""Compare corrected DDTP text in two local model passes. No DDTSS actions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_model_account_review import compare
from ddtp_queue_correct_worker import candidate_sha, sha

ROOT = Path(__file__).resolve().parent
BATCH = ROOT/'DDTP-signed-qa-fixes-004.json'
OUT = ROOT/'DDTP-signed-qa-fixes-004-semantic.json'

def main():
    raw = BATCH.read_bytes()
    report = json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    digest = hashlib.sha256(raw).hexdigest()
    if report['batch_sha256'] != digest:
        raise ValueError('Stale QA')
    checks = {r['package']: r for r in report['rows']}
    results = []
    for row in json.loads(raw):
        check = checks[row['package']]
        if (sha(row['original_short'],row['original_long']) != row['source_sha256']
            or check['candidate_sha256'] != candidate_sha(row)
            or not check['all_five_reports_current'] or check['lint_errors']):
            raise ValueError('Invalid QA')
        first = compare(row, 'yeager')
        second = compare(row, 'malin')
        results.append(dict(package=row['package'],source_sha256=row['source_sha256'],
            candidate_sha256=candidate_sha(row),first=first,second=second,
            verdict='equivalent' if all(x['verdict']=='equivalent' for x in first+second)
                    else 'needs_check'))
    OUT.write_text(json.dumps(dict(batch_sha256=digest,model='qwen3-local',
        method='two local comparison prompts; no account actions or independent human review',
        checked_at=time.time(),rows=results),ensure_ascii=False,indent=2)+'\n')
    print([(r['package'],r['verdict']) for r in results],flush=True)

if __name__ == '__main__':
    main()
