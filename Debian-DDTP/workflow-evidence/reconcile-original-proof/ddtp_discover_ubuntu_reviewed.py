#!/usr/bin/env python3
"""Discover separately reviewed Ubuntu corrections and route them to local QA."""
import argparse
import fcntl
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from ddtp_offline_review import ROOT, SPOOL, connect

PREFIX='DDTP-ubuntu-reuse-local-audit-002-corrected-'
BATCHES=('002','003')

def discover(root,batch_id='002'):
    pattern=re.compile(r'malin-independent-ubuntu-reuse-'+batch_id+r'-corrected-(first10|[0-9]{3}-[0-9]{3}(?:-lint)?)\.json')
    for review in sorted(root.glob('malin-independent-ubuntu-reuse-'+batch_id+'-corrected-*.json')):
        match=pattern.fullmatch(review.name)
        if not match:continue
        stem='DDTP-ubuntu-reuse-local-audit-'+batch_id+'-corrected-'+match.group(1)
        files=[root/(stem+suffix) for suffix in ('.json','-manifest.json','-author.json','-alla-granskningar.json')]
        if all(p.is_file() for p in files):
            yield stem,review,files

def discover_originals(root,batch_id='002'):
    pattern=re.compile(r'malin-independent-ubuntu-reuse-'+batch_id+r'-original-([0-9]{3}-[0-9]{3})\.json')
    for review in sorted(root.glob('malin-independent-ubuntu-reuse-'+batch_id+'-original-*.json')):
        match=pattern.fullmatch(review.name)
        if not match:continue
        checkpoint=match.group(1)
        prefix='DDTP-ubuntu-reuse-local-audit-'+batch_id+'-author-triage-'
        first=root/(prefix+'first10.json')
        author=first if checkpoint=='000-009' and first.is_file() else root/(prefix+checkpoint+'.json')
        if author.is_file():
            stem='original-'+(batch_id+'-' if batch_id!='002' else '')+checkpoint
            yield stem,review,[author]

def fingerprint(root, review, files,batch_id='002'):
    base='DDTP-ubuntu-reuse-local-audit-'+batch_id
    paths=[root/(base+'.json'),root/(base+'-alla-granskningar.json'),*files,review]
    return hashlib.sha256(json.dumps([(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
                                      for p in paths],sort_keys=True).encode()).hexdigest()

def run(limit,apply):
    SPOOL.mkdir(exist_ok=True)
    with (SPOOL/'worker-ubuntu-reviewed-intake.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return dict(busy=True)
        db=connect()
        db.execute("""CREATE TABLE IF NOT EXISTS ubuntu_reviewed_intakes (
          stem TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, result TEXT NOT NULL)""")
        db.commit()
        counts=dict(processed=0,unchanged=0,deferred=0)
        try:
            tasks=[(batch_id,*task) for batch_id in BATCHES
                   for task in [*discover(ROOT,batch_id),*discover_originals(ROOT,batch_id)]]
            for batch_id,stem,review,files in tasks:
                try:
                    token=fingerprint(ROOT,review,files,batch_id)
                    saved=db.execute('SELECT fingerprint FROM ubuntu_reviewed_intakes WHERE stem=?',(stem,)).fetchone()
                    if saved and saved[0]==token:
                        counts['unchanged']+=1;continue
                    if saved and not stem.startswith('original-'):
                        # Changed evidence after intake needs explicit reconciliation.
                        print(stem,'changed after intake; retained for reconciliation',flush=True)
                        counts['deferred']+=1;continue
                    if stem.startswith('original-'):
                        cmd=[sys.executable,str(ROOT/'ddtp_ubuntu_reuse_hold.py'),'release',
                             '--author',str(files[0]),'--review',str(review)]
                        cmd.insert(2,'--batch-id');cmd.insert(3,batch_id)
                    else:
                        cmd=[sys.executable,str(ROOT/'ddtp_replace_ubuntu_reviewed_002.py'),
                             '--batch-id',batch_id,'--stem',stem,'--review',str(review)]
                    if apply:cmd.append('--apply')
                    proc=subprocess.run(cmd,capture_output=True,text=True,timeout=180,check=True)
                    result=json.loads(proc.stdout)
                    if fingerprint(ROOT,review,files,batch_id)!=token:
                        raise ValueError('Evidence changed during intake')
                    if apply:
                        with db:
                            if saved:
                                changed=db.execute('UPDATE ubuntu_reviewed_intakes SET fingerprint=?,result=? WHERE stem=? AND fingerprint=?',
                                    (token,json.dumps(result),stem,saved[0])).rowcount
                                if changed!=1:raise ValueError('Receipt changed during reconciliation')
                            else:
                                db.execute('INSERT INTO ubuntu_reviewed_intakes VALUES(?,?,?)',
                                           (stem,token,json.dumps(result)))
                    counts['processed']+=1
                    print(stem,result,flush=True)
                    if counts['processed']>=limit:break
                except (OSError,ValueError,subprocess.SubprocessError) as exc:
                    counts['deferred']+=1
                    detail=(exc.stderr or '')[-240:].strip() if isinstance(exc,subprocess.CalledProcessError) else ''
                    print(stem,'deferred',type(exc).__name__,detail,flush=True)
        finally:db.close()
        return counts

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=5)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    if not 1<=args.limit<=20:parser.error('limit must be 1..20')
    print(json.dumps(run(args.limit,args.apply)),flush=True)

if __name__=='__main__':main()
