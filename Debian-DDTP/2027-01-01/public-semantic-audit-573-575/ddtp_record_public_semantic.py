#!/usr/bin/env python3
"""Record an explicitly assessed public equivalent without making DDTSS writes."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import append, candidate_sha, sha

ROOT = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--audit', required=True, type=Path)
    p.add_argument('--batch', required=True)
    p.add_argument('--confirm-source-equivalent', action='store_true', required=True)
    args = p.parse_args()
    import re
    if not re.fullmatch(r'DDTP-public-semantic-audit-\d{3}\.json', args.audit.name):
        raise ValueError('Invalid audit name')
    if not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', args.batch):
        raise ValueError('Invalid signed batch')
    path = ROOT / args.audit.name
    raw = path.read_bytes()
    audit = json.loads(raw)
    qa = json.loads(path.with_name(path.stem+'-alla-granskningar.json').read_text())
    if qa['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA')
    proposals = {r['package']: r for r in json.loads((ROOT / args.batch).read_text())}
    checks = {r['package']: r for r in qa['rows']}
    with (ROOT / '.ddtp-signed-correction-queue.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        queue = ROOT / 'DDTP-signed-correction-queue.jsonl'
        latest = {r['package']: r for r in map(json.loads, queue.read_text().splitlines())}
        for row in audit:
            name = row['package']
            q, proposal = checks.get(name, {}), proposals.get(name, {})
            if (not row.get('public_readback') or not row.get('review_note')
                or not 0 <= time.time()-row.get('checked_at', 0) < 86400
                or sha(row['original_short'],row['original_long']) != row['source_sha256']
                or proposal.get('source_sha256') != row['source_sha256']
                or not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('candidate_sha256') != candidate_sha(row)
                or q.get('source_sha256') != row['source_sha256']
                or latest.get(name, {}).get('batch') != args.batch):
                raise ValueError('Evidence differs: '+name)
            append(queue, dict(package=name,batch=args.batch,status='public_source_equivalent',
                source_sha256=row['source_sha256'],public_candidate_sha256=candidate_sha(row),
                description_id=row['description_id'],evidence=path.name,
                evidence_sha256=hashlib.sha256(raw).hexdigest(),timestamp=time.time()))
            print(name, 'public source equivalent')


if __name__ == '__main__':
    main()
