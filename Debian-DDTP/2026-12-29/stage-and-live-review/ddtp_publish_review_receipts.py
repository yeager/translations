#!/usr/bin/env python3
"""Archive documented review receipts without claiming independent human review."""
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, PREFIX
from ddtp_account_language_pass import load_passes, account_pass
from ddtp_verified_completion import identity

def lines(path):
    if not path.exists(): return []
    out=[]
    for line in path.read_text().splitlines():
        try: out.append(json.loads(line))
        except ValueError: break
    return out

def digest(row):
    return hashlib.sha256(json.dumps(row,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def main():
    with (ROOT/'.ddtp-archive-publisher.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return
        if git('branch','--show-current').stdout.strip()!='main' or git('status','--porcelain').stdout.strip():
            raise RuntimeError('Archive checkout must be clean on main')
        git('fetch','origin','main')
        ahead=git('log','origin/main..HEAD','--format=%s').stdout.splitlines()
        if ahead:
            if not all(s.startswith(PREFIX) for s in ahead): raise RuntimeError('Unrecognized commits')
            push()
        else: git('rebase','origin/main')
        base=Path('Debian-DDTP/review-receipts')
        index_path=REPO/base/'index.json'
        index=json.loads(index_path.read_text()) if index_path.exists() else []
        seen=set(index)
        checks={}
        for r in lines(ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'):
            checks.setdefault(identity(r),[]).append(r)
        passes=load_passes()
        sources=[ROOT/'DDTP-documented-malin-reviews.jsonl',
                 ROOT/'DDTP-assistent-ordered-reviews-001.jsonl',
                 ROOT/'DDTP-live-queue-assistant-reviews.jsonl']
        chosen=[]
        for path in sources:
            for r in lines(path):
                token=digest(r)
                if (token in seen or r.get('status') not in ('reviewed','published')
                    or (r.get('owner')!='yeager' and not
                        (path.name=='DDTP-live-queue-assistant-reviews.jsonl'
                         and r.get('owner') and r.get('owner')!='malin'
                         and r.get('account')=='malin')) or not all(identity(r))
                    or r.get('account') not in ('malin','axel','alma')): continue
                stamp=r.get('timestamp',0)
                if r['account']=='malin':
                    evidence=[c for c in checks.get(identity(r),[])
                        if c.get('account_session')=='malin' and c.get('timestamp',float('inf'))<=stamp
                        and c.get('status') in ('passed','equivalent')]
                    proof=max(evidence,key=lambda c:c.get('timestamp',0),default=None)
                else:
                    proof=account_pass(passes,r['account'],r,r['candidate_sha256'],before=stamp)
                chosen.append(dict(receipt=r,comparison=proof,receipt_sha256=token))
                seen.add(token)
                if len(chosen)>=200: break
            if len(chosen)>=200: break
        if not chosen: return
        token=digest([r['receipt_sha256'] for r in chosen])[:16]
        rel=base/('batch-'+token)
        with tempfile.TemporaryDirectory(prefix='ddtp-review-archive-') as tmp:
            out=Path(tmp)/'batch'; out.mkdir()
            (out/'receipts.json').write_text(json.dumps(chosen,ensure_ascii=False,indent=2)+'\n')
            (out/'README.md').write_text('# Review receipts\n\nDocumented assistant/model comparisons and DDTSS receipts. Account labels do not establish independent human review. Publication requires a separate exact public readback. A missing comparison remains unverified.\n')
            (out/'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir())))
            run('gitleaks','dir',out,'--no-banner','--redact')
            (REPO/rel).parent.mkdir(parents=True,exist_ok=True)
            shutil.copytree(out,REPO/rel)
        index_path.write_text(json.dumps(sorted(seen),indent=2)+'\n')
        git('add','--sparse',rel.as_posix(),(base/'index.json').as_posix())
        git('commit','-m',PREFIX+'documented review receipts '+token)
        push()
        print('Archived',len(chosen),'review receipts',flush=True)
if __name__=='__main__': main()
