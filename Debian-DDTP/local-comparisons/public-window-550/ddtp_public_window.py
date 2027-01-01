"""Reconcile publications against multiple public readback journals for one hour."""
import argparse, datetime, json, time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index

def key(r):
    return tuple(r.get(k) for k in ('package','source_sha256','candidate_sha256'))

def records(path):
    if path.exists():
        with path.open() as stream:
            for line in stream:
                if line.strip():
                    yield json.loads(line)

def report(root,end):
    current,_=current_submitted_index(root)
    published={}
    for r in records(root/'DDTP-assistent-ordered-reviews-001.jsonl'):
        if r.get('status')=='published' and end-3600<r['timestamp']<=end:
            published[key(r)]=max(published.get(key(r),0),r['timestamp'])
    found={}
    terminal=root/'DDTP-terminal-public-readbacks.jsonl'
    for path in [*sorted(root.glob('DDTP-*-public-check.jsonl')),root/'DDTP-archive-publication-checks.jsonl',terminal]:
        for r in records(path):
            k=key(r)
            if k not in published or r.get('status') not in ('verified','pending','mismatch','source_differs','different','partial_or_missing'): continue
            desc=r.get('description_id')
            row=current.get(k[0],{})
            if not desc or desc!=row.get('description_id') or key(row)!=k: continue
            if r.get('url')!=f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv': continue
            if path==terminal:
                stamp=r['checked_at']
            elif r.get('submitted') is True:
                stamp=datetime.datetime.fromisoformat(r['timestamp_utc']).timestamp()
            else: continue
            if published[k]<=stamp<=time.time() and stamp>found.get(k,{}).get('checked_at',0):
                found[k]=dict(checked_at=stamp,status=r['status'],description_id=desc,url=r['url'],journal=path.name)
    return [dict(package=k[0],source_sha256=k[1],candidate_sha256=k[2],published_at=v,
                 **found.get(k,{'status':'unconfirmed'})) for k,v in sorted(published.items())]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--end',type=float,default=time.time())
    print(json.dumps(report(Path(__file__).resolve().parent,parser.parse_args().end),indent=2))
