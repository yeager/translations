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

REVIEW_PATTERN=re.compile(r'malin-independent-ubuntu-reuse-002-corrected-(first10|[0-9]{3}-[0-9]{3})\.json')
PREFIX='DDTP-ubuntu-reuse-local-audit-002-corrected-'

def discover(root):
    for review in sorted(root.glob('malin-independent-ubuntu-reuse-002-corrected-*.json')):
        match=REVIEW_PATTERN.fullmatch(review.name)
        if not match:continue
        stem=PREFIX+match.group(1)
        files=[root/(stem+suffix) for suffix in ('.json','-manifest.json','-author.json','-alla-granskningar.json')]
        if all(p.is_file() for p in files):
            yield stem,review,files

def fingerprint(root, review, files):
    paths=[root/'DDTP-ubuntu-reuse-local-audit-002.json',
           root/'DDTP-ubuntu-reuse-local-audit-002-alla-granskningar.json',*files,review]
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
            for stem,review,files in discover(ROOT):
                try:
                    token=fingerprint(ROOT,review,files)
                    saved=db.execute('SELECT fingerprint FROM ubuntu_reviewed_intakes WHERE stem=?',(stem,)).fetchone()
                    if saved and saved[0]==token:
                        counts['unchanged']+=1;continue
                    if saved:
                        # Changed evidence after intake needs explicit reconciliation.
                        print(stem,'changed after intake; retained for reconciliation',flush=True)
                        counts['deferred']+=1;continue
                    cmd=[sys.executable,str(ROOT/'ddtp_replace_ubuntu_reviewed_002.py'),
                         '--stem',stem,'--review',str(review)]
                    if apply:cmd.append('--apply')
                    proc=subprocess.run(cmd,capture_output=True,text=True,timeout=180,check=True)
                    result=json.loads(proc.stdout)
                    if fingerprint(ROOT,review,files)!=token:
                        raise ValueError('Evidence changed during intake')
                    if apply:
                        with db:
                            db.execute('INSERT INTO ubuntu_reviewed_intakes VALUES(?,?,?)',
                                       (stem,token,json.dumps(result)))
                    counts['processed']+=1
                    print(stem,result,flush=True)
                    if counts['processed']>=limit:break
                except (OSError,ValueError,subprocess.SubprocessError) as exc:
                    counts['deferred']+=1
                    print(stem,'deferred',type(exc).__name__,flush=True)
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
