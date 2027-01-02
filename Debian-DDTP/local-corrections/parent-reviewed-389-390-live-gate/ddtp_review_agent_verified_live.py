#!/usr/bin/env python3
"""Review exact live Yeager revisions backed by separate local comparisons."""
import argparse
from collections import Counter
import fcntl
import json
import time
from pathlib import Path
from ddtp_agent_review_evidence import verified_pass
from ddtp_import_compared_drafts import local_evidence
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import review_one, append, count
from ddtp_server_format import live_candidate_matches
from ddtp_send_parallel import source_form_matches
from ddtp_write_gate import documented_local_agent_review
from ddtp_package_flags import blocked_revisions

LOG = ROOT/'DDTP-agent-verified-live-malin.jsonl'


def identity(row):
    return (row.get('package'),row.get('source_sha256'),candidate_sha(row))


def candidates(db):
    tried = set()
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            r=json.loads(line)
            if (r.get('status') in ('attempt_started','reviewed','published','needs_check')
                or r.get('timestamp',0) > time.time()-21600):
                tried.add((r.get('package'),r.get('source_sha256'),r.get('candidate_sha256')))
    blocked=blocked_revisions()
    result=[]
    for raw,ev in db.execute("""SELECT item,evidence FROM jobs
            WHERE status IN ('assistant_compared','staged') ORDER BY rank,package"""):
        item,entry=json.loads(raw),json.loads(ev or '{}')
        key=identity(item)
        if (key in tried or key in blocked or not verified_pass(entry)
                or not local_evidence(item,key[1],key[2])
                or sha(item['original_short'],item['original_long'])!=key[1]):
            continue
        result.append((item,entry))
    return result


def run(limit, dry_run):
    from ddtp_queue_correct_worker import dc
    lock_dir=Path.home()/'.local/state/ddtp-sv'
    lock_dir.mkdir(parents=True,exist_ok=True)
    with (lock_dir/'separate-malin-writer.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return 0
        db=connect()
        try:rows=candidates(db)
        finally:db.close()
        if not rows:return 0
        dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
        client=dc.DDTSSClient('sv')
        if not client.is_logged_in('malin'):
            raise RuntimeError('Malin session unavailable')
        queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
        done=reads=0
        stats=Counter()
        for item,entry in rows:
            name,source,candidate=identity(item)
            q=queue.get(name)
            if not q:
                stats['not_pending']+=1
                continue
            if q.get('reviewed_by_you') or count(q.get('note'))!=0:
                stats['different_review_stage']+=1
                continue
            if reads>=min(10,limit*3):break
            reads+=1
            try:page=client.get_review_page(name)
            except Exception:
                stats['read_failed']+=1
                if not dry_run:
                    append(LOG,dict(package=name,source_sha256=source,
                        candidate_sha256=candidate,status='read_deferred',timestamp=time.time()))
                time.sleep(15)
                continue
            mismatch = ('different_owner' if page['owner']!='yeager' else
                'different_source' if not (
                    source_form_matches(page['short_orig'],item['original_short'])
                    and source_form_matches(page['long_orig'],item['original_long']))
                else 'different_translation' if not live_candidate_matches(item,page) else None)
            if mismatch:
                stats[mismatch]+=1
                if not dry_run:
                    append(LOG,dict(package=name,source_sha256=source,
                        candidate_sha256=candidate,status='read_deferred',timestamp=time.time()))
                time.sleep(15)
                continue
            if dry_run:
                print(name,'live match',flush=True)
            else:
                base=dict(package=name,source_sha256=source,candidate_sha256=candidate,
                    account='malin',method='separate_local_agent_and_live_text_check',
                    human_attestation=False,
                    local_report=entry['separate_local_comparison']['report'])
                with documented_local_agent_review(item,entry):
                    append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
                    try:
                        result=review_one(client,'malin',item,item,queue_snapshot=q,
                            expected_owner='yeager',
                            review_comment='Kontrollerad mot engelskt original och svensk språkgranskning.')
                        append(LOG,dict(base,**result,timestamp=time.time()))
                        print(name,result['status'],flush=True)
                    except Exception as exc:
                        append(LOG,dict(base,status='needs_check',error=str(exc)[:300],
                                        timestamp=time.time()))
                        print(name,'needs_check',flush=True)
            done+=1
            time.sleep(15)
            if done>=limit:break
        print('Live preflight',dict(stats),'read',reads,'matched',done,flush=True)
        return done


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=3)
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    if not 1<=args.limit<=10:parser.error('limit must be 1..10')
    print('Matched',run(args.limit,args.dry_run),flush=True)
