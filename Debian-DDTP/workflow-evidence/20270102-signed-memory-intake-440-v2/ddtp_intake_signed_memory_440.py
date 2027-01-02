#!/usr/bin/env python3
"""Stage exact 440 signed-memory revisions locally, with predecessor guards."""
import argparse, hashlib, json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_intake_corrected_081 import eligible
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import blocked_revisions, revision_blocked

BATCH=ROOT/'DDTP-parent-reviewed-440-v2.json'
QA=ROOT/'DDTP-parent-reviewed-440-v2-alla-granskningar.json'
COMPARISON=ROOT/'DDTP-parent-reviewed-440-v2-comparison.json'

def decision(active, previous):
    if not active:
        return 'insert'
    if len(active)==1 and active[0][0]==previous and active[0][1]=='model_pending':
        return 'replace'
    return 'skip'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    verify_indexes()
    candidates=list(eligible(BATCH,QA,COMPARISON))
    wanted={(r['package'],r['description_md5']):r for r in candidates}
    verified=set()
    for file in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md,name,lines in descriptions(INDEX/file):
            row=wanted.get((name,md))
            if row and lines and lines[0].startswith('Description-en: '):
                short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
                if ((short,long)==(row['original_short'],row['original_long'])
                    and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md):
                    verified.add((name,md))
    blocked=blocked_revisions()
    release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    db=connect()
    actions=[]
    try:
        db.execute('BEGIN IMMEDIATE')
        for key in sorted(verified):
            row=wanted[key]
            name,source,candidate=row['package'],row['source_sha256'],candidate_sha(row)
            if revision_blocked(row,blocked):
                continue
            if db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                          (name,source,candidate)).fetchone():
                continue
            active=db.execute("SELECT candidate,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                              (name,source)).fetchall()
            action=decision(active,row.get('previous_candidate_sha256'))
            if action=='skip':
                continue
            actions.append(dict(package=name,source_sha256=source,candidate_sha256=candidate,
                                previous_candidate_sha256=row.get('previous_candidate_sha256'),action=action))
            if not args.apply:
                continue
            if action=='replace':
                changed=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                                   (name,source,row['previous_candidate_sha256'])).rowcount
                if changed!=1:
                    raise RuntimeError('Predecessor changed')
            item=dict(row,signed_release_sha256=release)
            db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,'qa_pending')",
                       (name,source,candidate,row['popcon_rank'],release,json.dumps(item,ensure_ascii=False)))
        if args.apply:
            db.commit()
        else:
            db.rollback()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
    print(json.dumps(dict(applied=args.apply,actions=actions),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
