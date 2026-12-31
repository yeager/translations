#!/usr/bin/env python3
"""Read-only public checks for revisions deferred after leaving DDTSS."""
import fcntl
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import public_exact
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
import ddtp_network_backoff as network

ROOT=Path(__file__).resolve().parent
FLAGS=ROOT/'DDTP-package-needs-check.jsonl'
LOG=ROOT/'DDTP-deferred-public-readbacks.jsonl'

def read_rows(path):
    if not path.exists(): return []
    rows=[]
    for line in path.read_text().splitlines():
        try: rows.append(json.loads(line))
        except ValueError: continue
    return rows

def select(flags, checks, records, items, now):
    latest={}
    for f in flags:
        key=(f.get('package'),f.get('source_sha256'),f.get('candidate_sha256'))
        if f.get('stage')=='publication_check': latest[key]=f
    prior={}
    for c in checks:
        prior[(c.get('package'),c.get('source_sha256'),c.get('candidate_sha256'))]=c
    jobs=[]
    for key in latest:
        name,source,target=key
        r=items.get(name)
        rec=records.get(name,{})
        if (not r or not rec.get('description_id') or sha(r['original_short'],r['original_long'])!=source
            or candidate_sha(r)!=target or requires_scope_review(r['original_short'],r['original_long'])
            or RISK.search(r['original_short']+' '+r['original_long'])): continue
        p=prior.get(key,{})
        if p.get('status')=='exact_public' or p.get('checked_at',0)>now-86400: continue
        jobs.append((key,r,int(rec['description_id'])))
    return sorted(jobs,key=lambda x:(x[1].get('popcon_rank') or 2**31,x[0][0]))

def main():
    if network.waiting(): return
    records,items=current_submitted_index(ROOT)
    jobs=select(read_rows(FLAGS),read_rows(LOG),records,items,time.time())
    for key,r,desc in jobs[:5]:
        try:
            matched=public_exact(key[0],r['original_short'],r['original_long'],
                r['candidate_short'],r['candidate_long'],description_ids=[desc])
            status='exact_public' if matched==desc else 'public_not_exact'
        except (OSError,ValueError) as exc:
            status='read_deferred'
            if network.transport_error(exc): network.record_failure()
        record=dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
                    description_id=desc,status=status,checked_at=time.time(),
                    scope='Public text only; does not establish missing account reviews or signed release inclusion.')
        with LOG.open('a') as f:
            f.write(json.dumps(record,ensure_ascii=False)+'\n')
        print(key[0],status,flush=True)
        if status=='read_deferred': break
        time.sleep(15)

if __name__=='__main__':
    with (ROOT/'.ddtp-deferred-public.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: raise SystemExit(0)
        main()
