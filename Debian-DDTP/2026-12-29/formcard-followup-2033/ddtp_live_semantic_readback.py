#!/usr/bin/env python3
"""Read back locally compared DDTP revisions. Never submits or votes."""
import argparse
import fcntl
import json
import sqlite3
import time
from pathlib import Path

from ddtp_queue_correct_worker import dc, candidate_sha, sha
from ddtp_queue_review_corrected import canon
from ddtp_verify_public import public_description
from ddtp_send_parallel import verify_description

ROOT=Path(__file__).resolve().parent

def matches(page, row):
    return (canon(page['short_orig']) == canon(row['original_short'])
            and canon(page['long_orig']) == canon(row['original_long'])
            and canon(page['short_trans']) == canon(row['candidate_short'])
            and canon(page['long_trans']) == canon(row['candidate_long']))

def source_assessments(path):
    if not path.exists():return set()
    result=set()
    for line in path.read_text().splitlines():
        try:
            r=json.loads(line)
            if (r.get('status')=='source_equivalent'
                and r.get('method')=='assistant_source_comparison' and r.get('note')):
                result.add(tuple(r[k] for k in ('revision','package','source_sha256','candidate_sha256')))
        except (ValueError,KeyError,TypeError):
            continue
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=3)
    parser.add_argument('--package',help='Restrict to one package')
    args=parser.parse_args()
    if not 1<=args.limit<=20:parser.error('limit must be 1..20')
    with (ROOT/'.ddtp-live-readback.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        db=sqlite3.connect(ROOT/'.ddtp-live-readback.sqlite3')
        db.execute("""CREATE TABLE IF NOT EXISTS checks (
            revision TEXT PRIMARY KEY, package TEXT, checked REAL, status TEXT, evidence TEXT)""")
        db.commit()
        source=sqlite3.connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
        prior={rev:(stamp,status) for rev,stamp,status in db.execute('SELECT revision,checked,status FROM checks')}
        assessed=source_assessments(ROOT/'DDTP-live-source-assessments.jsonl')
        rows=[]
        for revision,name,verdict,raw in source.execute('SELECT revision,package,verdict,evidence FROM comparisons'):
            evidence=json.loads(raw)
            key=(revision,name,evidence.get('source_sha256'),evidence.get('candidate_sha256'))
            if verdict=='equivalent' or (verdict=='needs_check' and key in assessed):
                rows.append((revision,name,raw))
        def due(rev):
            stamp,status=prior.get(rev,(0,''))
            return time.time()-stamp >= (86400 if status=='public_exact' else 3600)
        rows=[r for r in rows if due(r[0]) and (not args.package or r[1]==args.package)]
        rows.sort(key=lambda r:(prior.get(r[0],(0,''))[0],r[1]))
        dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
        client=dc.DDTSSClient('sv')
        for revision,name,raw in rows[:args.limit]:
            e=json.loads(raw); row=e['snapshot']
            if (e['source_sha256'] != sha(row['original_short'],row['original_long'])
                or e['candidate_sha256'] != candidate_sha(row)
                or (e['verdict']!='equivalent' and (revision,name,e['source_sha256'],
                    e['candidate_sha256']) not in assessed)):
                raise ValueError('Comparison evidence changed')
            result=dict(revision=revision,package=name,source_sha256=e['source_sha256'],
                        candidate_sha256=e['candidate_sha256'],checked_at=time.time(),
                        comparison_version=e['version'],status='needs_check')
            try:
                try:
                    page=client.get_review_page(name)
                except dc.DDTSSError as exc:
                    # DDTSS also returns this specific condition as a generic error.
                    if isinstance(exc,dc.DDTSSNotFoundError) or str(exc)==f'Package {name} no longer available for review':
                        page=None
                    else:
                        raise
                if page is not None:
                    result.update(status='pending_exact' if matches(page,row) else 'live_changed',
                                  owner=page['owner'])
                else:
                    desc=verify_description(row,delay=15)
                    time.sleep(15)
                    url,short,long=public_description(name,desc)
                    exact=(short is not None and canon(short)==canon(row['candidate_short'])
                           and canon(long)==canon(row['candidate_long']))
                    result.update(status='public_exact' if exact else 'public_differs',
                                  description_id=desc,url=url,
                                  public_short=short,public_long=long)
            except Exception as exc:
                result.update(status='read_deferred',error_type=type(exc).__name__)
            with db:
                db.execute('INSERT OR REPLACE INTO checks VALUES (?,?,?,?,?)',
                    (revision,name,result['checked_at'],result['status'],json.dumps(result,ensure_ascii=False)))
            print(name,result['status'],flush=True)
            time.sleep(15)
        source.close();db.close()

if __name__=='__main__':main()
