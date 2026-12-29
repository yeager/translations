#!/usr/bin/env python3
"""Compare the captured flagged revisions without changing DDTSS."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_model_account_review import compare
from ddtp_queue_correct_worker import candidate_sha,sha

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-live-flagged-source-review-001.json'
OUT=ROOT/'DDTP-live-flagged-source-review-001-semantic.json'

def main():
    raw=BATCH.read_bytes()
    qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
    checks={r['package']:r for r in qa['rows']}
    results=[]
    for row in json.loads(raw):
        q=checks[row['package']]
        if (not q['all_five_reports_current'] or q['lint_errors']
            or q['source_sha256']!=sha(row['original_short'],row['original_long'])
            or q['candidate_sha256']!=candidate_sha(row)):
            raise ValueError('QA differs')
        result=dict(package=row['package'],source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row))
        try:
            first=compare(row,'yeager');second=compare(row,'malin')
            result.update(first=first,second=second,
                verdict='equivalent' if all(x['verdict']=='equivalent' for x in first+second) else 'needs_check')
        except Exception as exc:
            result.update(verdict='deferred',error_type=type(exc).__name__)
        results.append(result)
        print(row['package'],result['verdict'],flush=True)
    OUT.write_text(json.dumps(dict(batch_sha256=qa['batch_sha256'],model='qwen3-local',
        method='two local source comparison prompts',checked_at=time.time(),rows=results),
        ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
