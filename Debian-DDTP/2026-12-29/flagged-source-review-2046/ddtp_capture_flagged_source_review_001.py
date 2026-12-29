#!/usr/bin/env python3
"""Capture current revisions for targeted source comparison. Read-only."""
import json
import sqlite3
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent
NAMES=('libdate-manip-perl','fonts-crosextra-carlito','python3-yarl')
OUT=ROOT/'DDTP-live-flagged-source-review-001.json'

def main():
    if OUT.exists():raise ValueError('Snapshot exists')
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
    client=dc.DDTSSClient('sv')
    db=sqlite3.connect(f'file:{ROOT}/.ddtp-live-review-audit.sqlite3?mode=ro',uri=True)
    rows=[]
    for name in NAMES:
        old=json.loads(db.execute('SELECT data FROM audit WHERE package=?',(name,)).fetchone()[0])
        try:
            page=client.get_review_page(name)
        except dc.DDTSSError as exc:
            if str(exc)!=f'Package {name} no longer available for review':
                print(name,type(exc).__name__,'deferred',flush=True)
                time.sleep(15);continue
            base=dict(package=name,source_sha256=old['source_sha256'],
                      candidate_sha256=candidate_sha(old),checked_at=time.time())
            try:
                desc=verify_description(old,delay=15)
                time.sleep(15)
                url,short,long=public_description(name,desc)
                exact=(short is not None and canon(short)==canon(old['candidate_short'])
                       and canon(long)==canon(old['candidate_long']))
                result=dict(base,description_id=desc,url=url,
                            status='public_exact' if exact else 'public_differs')
            except Exception as error:
                result=dict(base,status='deferred',error_type=type(error).__name__)
            with (ROOT/'DDTP-live-flagged-source-public.jsonl').open('a') as f:
                f.write(json.dumps(result,ensure_ascii=False)+'\n')
            print(name,result['status'],flush=True)
            time.sleep(15);continue
        if (canon(page['short_orig'])!=canon(old['original_short'])
            or canon(page['long_orig'])!=canon(old['original_long'])
            or canon(page['short_trans'])!=canon(old['candidate_short'])
            or canon(page['long_trans'])!=canon(old['candidate_long'])):
            print(name,'revision changed; deferred',flush=True)
        else:
            rows.append(dict(package=name,owner=page['owner'],original_short=page['short_orig'],
                original_long=page['long_orig'],source_sha256=sha(page['short_orig'],page['long_orig']),
                candidate_short=page['short_trans'],candidate_long=page['long_trans'],advisory_only=True))
            print(name,'captured',flush=True)
        time.sleep(15)
    if rows:OUT.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
