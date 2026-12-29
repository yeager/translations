#!/usr/bin/env python3
"""Apply documented Malin reviews to exact, independently captured live snapshots."""
import argparse
import fcntl
import json
import sqlite3
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import review_one, queue_item, public_exact, live_candidate_matches, source_form_matches
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_live_semantic_review import eligible, VERSION
from ddtp_model_account_review import segments
from ddtp_package_flags import blocked_revisions
from ddtp_write_gate import documented_assistant_review

ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-live-queue-assistant-reviews.jsonl'
CHECKS=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def read(path):
    if not path.exists(): return []
    out=[]
    for line in path.read_text().splitlines():
        try: out.append(json.loads(line))
        except ValueError: break
    return out

def valid_parts(parts, row):
    return (isinstance(parts,list) and len(parts)==len(segments(row))
            and all(p.get('index')==i and p.get('verdict')=='equivalent'
                    and isinstance(p.get('reason'),str) and p['reason'].strip()
                    for i,p in enumerate(parts)))

def candidates():
    _, owned=current_submitted_index(ROOT)
    attempted={(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
               for r in read(LOG) if r.get('status') in
               ('attempt_started','reviewed','published','needs_check')}
    blocked=blocked_revisions()
    db=sqlite3.connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
    audit=sqlite3.connect(f'file:{ROOT}/.ddtp-live-review-audit.sqlite3?mode=ro',uri=True)
    result=[]
    try:
        for revision,name,checked,verdict,raw in db.execute(
                'SELECT revision,package,checked,verdict,evidence FROM comparisons WHERE version=?',
                (VERSION,)):
            if verdict!='equivalent' or checked<time.time()-86400 or name in owned: continue
            live=audit.execute('SELECT revision,checked FROM audit WHERE package=?',(name,)).fetchone()
            if not live or live[0]!=revision or live[1]<time.time()-86400: continue
            e=json.loads(raw); row=e.get('snapshot',{}); qa=e.get('qa',{})
            if (e.get('model')!='qwen3-local' or e.get('revision')!=revision
                or row.get('owner') in (None,'malin') or not eligible(row,qa,name)
                or e.get('source_sha256')!=row.get('source_sha256')
                or e.get('candidate_sha256')!=candidate_sha(row)
                or not valid_parts(e.get('first'),row) or not valid_parts(e.get('second'),row)):
                continue
            key=(name,row['source_sha256'],candidate_sha(row))
            if key in attempted or key in blocked or sha(row['original_short'],row['original_long'])!=key[1]:
                continue
            result.append((row.get('popcon_rank') or 2147483647,name,row,e))
    finally:
        db.close(); audit.close()
    return sorted(result,key=lambda x:(x[0],x[1]))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=3)
    parser.add_argument('--dry-run',action='store_true')
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--review',action='store_true',help='Review eligible live snapshots')
    args=parser.parse_args()
    if not 1<=args.limit<=10: parser.error('limit must be 1..10')
    with (ROOT/'.ddtp-live-snapshot-review.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return
        if args.verify:
            latest={}
            for r in read(LOG):
                latest[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
            db=sqlite3.connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
            try:
                checked=0
                for r in latest.values():
                    if checked>=args.limit: break
                    if r.get('status')!='reviewed' or time.time()-r.get('checked_at',0)<86400:
                        continue
                    found=db.execute('SELECT evidence FROM comparisons WHERE version=? AND revision=?',
                                     (VERSION,r['snapshot_revision'])).fetchone()
                    if not found: continue
                    row=json.loads(found[0])['snapshot']
                    if (row['package']!=r['package'] or row['source_sha256']!=r['source_sha256']
                        or candidate_sha(row)!=r['candidate_sha256']): continue
                    if args.dry_run: print(r['package'],'verification due'); continue
                    try:
                        desc=public_exact(r['package'],row['original_short'],row['original_long'],
                                          row['candidate_short'],row['candidate_long'])
                    except (OSError,ValueError) as exc:
                        append(LOG,dict(r,checked_at=time.time(),public_error=type(exc).__name__))
                        checked+=1
                        continue
                    append(LOG,dict(r,status='published' if desc else 'reviewed',
                                    description_id=desc,checked_at=time.time()))
                    checked+=1
                    time.sleep(15)
            finally: db.close()
            return
        jobs=candidates()
        print('Eligible live snapshots',len(jobs),flush=True)
        if args.dry_run or not jobs:return
        dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
        client=dc.DDTSSClient('sv')
        if not client.is_logged_in('malin'): raise RuntimeError('Malin session unavailable')
        queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
        for _,name,row,e in jobs[:args.limit]:
            q=queue.get(name)
            if not q or q.get('reviewed_by_you'):continue
            base=dict(package=name,source_sha256=row['source_sha256'],
                      candidate_sha256=candidate_sha(row),account='malin',owner=row['owner'],
                      snapshot_revision=e['revision'])
            try:
                page=client.get_review_page(name)
                if (page['owner']!=row['owner']
                    or not source_form_matches(page['short_orig'],row['original_short'])
                    or not source_form_matches(page['long_orig'],row['original_long'])
                    or not live_candidate_matches(row,page)):
                    append(LOG,dict(base,status='needs_check',reason='Live revision changed',timestamp=time.time()))
                    continue
                append(CHECKS,dict(base,method='local_model_source_comparison',
                       account_session='malin',model='qwen3-local',status='passed',
                       segments=e['second'],timestamp=time.time(),
                       note='Separat lokal källjämförelse av den aktuella revisionen.'))
                def before_post():
                    fresh=queue_item(client,name)
                    if not fresh or fresh.get('reviewed_by_you') or fresh.get('note')!=q.get('note'):
                        raise ValueError('Live review state changed')
                    append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
                with documented_assistant_review(name,'malin',base['source_sha256'],
                                                 base['candidate_sha256'],item=row):
                    result=review_one(client,'malin',row,row,queue_snapshot=q,
                         expected_owner=row['owner'],before_post=before_post,
                         review_comment='Separat källjämförelse med lokal språkmodell på uppdrag.')
                append(LOG,dict(base,**result,review_method='local_model_source_comparison',
                                timestamp=time.time()))
                print(name,result['status'],flush=True)
            except Exception as exc:
                append(LOG,dict(base,status='needs_check',reason=str(exc)[:180],timestamp=time.time()))
                print(name,'deferred',type(exc).__name__,flush=True)
            time.sleep(15)
if __name__=='__main__':main()
