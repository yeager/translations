#!/usr/bin/env python3
"""Reuse exact, documented live source comparisons without repeating inference."""
import fcntl
import json
import sqlite3
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_live_semantic_review import eligible, VERSION
from ddtp_live_snapshot_review import valid_parts
from ddtp_queue_correct_worker import candidate_sha, append
from ddtp_queue_correct_worker import sha
from ddtp_package_flags import blocked_revisions

ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def same_display_source(saved, snapshot):
    """Accept only DDTSS's leading-space normalization, not changed wording."""
    return (sha(saved['original_short'], saved['original_long']) == saved['source_sha256']
            and sha(snapshot['original_short'], snapshot['original_long']) == snapshot['source_sha256']
            and saved['original_short'] == snapshot['original_short']
            and (saved['original_long'] == snapshot['original_long']
                 or saved['original_long'] == ' ' + snapshot['original_long']))

def eligible_imports(records,rows,comparisons,audit,previous,blocked,now):
    for revision,name,checked,verdict,raw in comparisons:
        row=rows.get(name); saved=records.get(name,{})
        live=audit.get(name)
        if (not row or verdict!='equivalent' or checked<now-86400 or not live
            or live[0]!=revision or live[1]<now-86400 or checked<saved.get('timestamp',float('inf'))):
            continue
        e=json.loads(raw); snap=e.get('snapshot',{}); qa=e.get('qa',{})
        key=(name,row['source_sha256'],candidate_sha(row))
        if (key in blocked or key in previous or snap.get('owner')!='yeager'
            or e.get('model')!='qwen3-local' or e.get('revision')!=revision
            or e.get('source_sha256')!=snap.get('source_sha256')
            or e.get('candidate_sha256')!=key[2]
            or not same_display_source(row,snap) or candidate_sha(snap)!=key[2]
            or not eligible(snap,qa,name) or not valid_parts(e.get('first'),snap)
            or not valid_parts(e.get('second'),snap)):
            continue
        yield dict(package=name,source_sha256=key[1],candidate_sha256=key[2],
            method='local_model_source_comparison',account_session='malin',model='qwen3-local',
            status='passed',segments=e['second'],timestamp=e['checked_at'],imported_at=now,
            snapshot_revision=revision,live_source_sha256=snap['source_sha256'],
            note='Separat lokal källjämförelse av den aktuella revisionen.')

def main():
    with (ROOT/'.ddtp-live-semantic-import.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        records,rows=current_submitted_index(ROOT)
        db=sqlite3.connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
        a=sqlite3.connect(f'file:{ROOT}/.ddtp-live-review-audit.sqlite3?mode=ro',uri=True)
        try:
            audit={n:(rev,t) for n,rev,t in a.execute('SELECT package,revision,checked FROM audit')}
            previous=set()
            if LOG.exists():
                for line in LOG.read_text().splitlines():
                    try:r=json.loads(line)
                    except ValueError:break
                    previous.add((r.get('package'),r.get('source_sha256'),r.get('candidate_sha256')))
            jobs=list(eligible_imports(records,rows,db.execute(
                'SELECT revision,package,checked,verdict,evidence FROM comparisons WHERE version=?',
                (VERSION,)),audit,previous,blocked_revisions(),time.time()))
            for r in jobs: append(LOG,r)
            print('Imported',len(jobs),'exact live comparisons',flush=True)
        finally: db.close();a.close()
if __name__=='__main__':main()
