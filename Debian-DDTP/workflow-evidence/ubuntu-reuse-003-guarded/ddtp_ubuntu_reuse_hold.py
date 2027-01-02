#!/usr/bin/env python3
"""Hold original Ubuntu revisions until exact local semantic evidence permits release."""
import argparse
import collections
import fcntl
import hashlib
import json
import os
import time
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_review import ROOT, connect, qa_row_usable
from ddtp_package_flags import PATH
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_semantic_hold import semantic_hold
from ddtp_workbench_semantic_stage import source_held
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_model_account_review import segments
from ddtp_send_parallel import validate

BATCH_ID='002'
BASE=ROOT/'DDTP-ubuntu-reuse-local-audit-002'
BATCH=Path(str(BASE)+'.json')
QA=Path(str(BASE)+'-alla-granskningar.json')
REASON='Ubuntu 002: independent semantic comparison required before promotion'

def configure(batch_id):
    global BATCH_ID,BASE,BATCH,QA,REASON
    if batch_id not in ('002','003'):
        raise ValueError('Unsupported Ubuntu batch')
    BATCH_ID=batch_id
    BASE=ROOT/('DDTP-ubuntu-reuse-local-audit-'+batch_id)
    BATCH=Path(str(BASE)+'.json')
    QA=Path(str(BASE)+'-alla-granskningar.json')
    REASON=f'Ubuntu {batch_id}: independent semantic comparison required before promotion'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def original_rows():
    rows=json.loads(BATCH.read_text())
    qa=json.loads(QA.read_text())
    if qa.get('batch_sha256')!=digest(BATCH):raise ValueError('Stale original QA')
    checks={r['package']:r for r in qa['rows']}
    if len(checks)!=len(rows) or len({r['package'] for r in rows})!=len(rows):
        raise ValueError('Duplicate or missing original evidence')
    for r in rows:
        q=checks[r['package']]
        if (sha(r['original_short'],r['original_long'])!=r['source_sha256']
            or q.get('source_sha256')!=r['source_sha256']
            or q.get('candidate_sha256')!=candidate_sha(r)):
            raise ValueError('Original hash mismatch')
    return rows,checks

def append_events(events, path=PATH):
    """Append a group while sharing the ordinary flags journal lock."""
    with path.open('a+',encoding='utf-8') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        f.seek(0)
        latest={}
        for line in f:
            try:r=json.loads(line)
            except ValueError:continue
            latest[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
        written=[]
        for event in events:
            key=(event['package'],event['source_sha256'],event['candidate_sha256'])
            prior=latest.get(key,{})
            if event['stage']=='manual_hold' and prior.get('stage')=='manual_hold':continue
            # Never re-hold a revision already explicitly resolved by this workflow.
            if event['stage']=='manual_hold' and (prior.get('stage')=='source_comparison_resolved'
                    and prior.get('reason','').startswith(f'Ubuntu {BATCH_ID}:')):continue
            if (event['stage']=='source_comparison_resolved'
                and prior.get('stage')==event['stage'] and prior.get('reason')==event['reason']):
                written.append(key);continue  # Recover after a journal/DB interruption.
            if event['stage']=='source_comparison_resolved' and (
                    prior.get('stage')!='manual_hold' or prior.get('reason')!=REASON):continue
            if (prior.get('stage')==event['stage'] and prior.get('reason')==event['reason']):continue
            fingerprint=hashlib.sha256(json.dumps(event,sort_keys=True).encode()).hexdigest()
            f.write(json.dumps(dict(event,fingerprint=fingerprint,timestamp=time.time()),ensure_ascii=False)+'\n')
            latest[key]=event;written.append(key)
        f.flush();os.fsync(f.fileno())
        return written

def event(row,stage,reason):
    return dict(package=row['package'],stage=stage,reason=reason,
                source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row))

def hold():
    rows,_=original_rows()
    count=len(append_events([event(r,'manual_hold',REASON) for r in rows]))
    db=connect()
    with db:
        db.execute('BEGIN IMMEDIATE')
        changed=0
        for r in rows:
            changed+=db.execute("""UPDATE jobs SET status='needs_check',retry=0,evidence=?
                WHERE package=? AND source=? AND candidate=?
                AND status IN ('qa_pending','model_pending','local_compared','assistant_compared')""",
                (json.dumps(dict(reason=REASON,batch_sha256=digest(BATCH),qa_sha256=digest(QA))),
                 r['package'],r['source_sha256'],candidate_sha(r))).rowcount
    db.close()
    return dict(events=count,queue_rows_held=changed,original_rows=len(rows))

def release_candidates(author_path,review_path):
    rows,checks=original_rows()
    originals={r['package']:r for r in rows}
    author=json.loads(author_path.read_text()); review=json.loads(review_path.read_text())
    # The first ten were semantically read before the full QA run. Their
    # separate review binds the completed QA, and every row is revalidated.
    early_author=(BATCH_ID=='002' and author_path.name=='DDTP-ubuntu-reuse-local-audit-002-author-triage-first10.json'
                  and author.get('qa_status')=='full 500-row QA pending at time of this semantic triage'
                  and 'qa_sha256' not in author)
    if (author.get('reviewer') not in ('assistant-author-semantic-review','assistant-author-semantic-review-role')
        or review.get('reviewer')!='separate-agent-malin-role'
        or review.get('signed_source_verified') is not True
        or author.get('batch_sha256')!=digest(BATCH)
        or (not early_author and author.get('qa_sha256')!=digest(QA))
        or review.get('batch_sha256')!=digest(BATCH) or review.get('qa_sha256')!=digest(QA)):
        raise ValueError('Stale or incorrectly attributed semantic proof')
    def index(rows):
        result={r['package']:r for r in rows}
        if len(result)!=len(rows):raise ValueError('Duplicate semantic proof')
        return result
    authors=index(author['rows']); reviews=index(review['rows'])
    if not (set(authors)|set(reviews))<=set(originals):
        raise ValueError('Unknown reviewed package')
    result=[]
    for name in sorted(set(authors)&set(reviews)):
        if name not in originals:raise ValueError('Unknown reviewed package')
        row=originals[name]; q=checks[name]; a=authors[name]; b=reviews[name]
        s,c=row['source_sha256'],candidate_sha(row)
        expected=['short']+[f'paragraph-{i}' for i in range(1,len(segments(row)))]
        author_segments=a.get('segments',[])
        if a.get('finding')=='semantically_equivalent' and b.get('verdict')=='equivalent':
            if ([seg.get('field') for seg in author_segments]!=expected
                or any(not seg.get('note','').strip() for seg in author_segments)
                or a.get('source_sha256')!=s or b.get('source_sha256')!=s
                or a.get('candidate_sha256')!=c or b.get('candidate_sha256')!=c):
                raise ValueError('Incomplete or stale equivalent proof: '+name)
        if (not qa_row_usable(q,s,c) or a.get('source_sha256')!=s or b.get('source_sha256')!=s
            or a.get('candidate_sha256')!=c or b.get('candidate_sha256')!=c
            or a.get('finding')!='semantically_equivalent' or b.get('verdict')!='equivalent'
            or [seg.get('field') for seg in author_segments]!=expected
            or any(not seg.get('note','').strip() for seg in author_segments)
            or not b.get('note','').strip()
            or requires_scope_review(row['original_short'],row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])
            or structure_issues(row['original_long'],row['candidate_long'])
            or source_held(row) or semantic_hold(row)):continue
        try:validate(dict(row,language_checked=True))  # format check only
        except ValueError:continue
        result.append(row)
    return result

def release(author_path,review_path,apply):
    fingerprint=(digest(BATCH),digest(QA),digest(author_path),digest(review_path))
    verify_indexes()
    release_sha=digest(INDEX/'InRelease')
    rows=release_candidates(author_path,review_path)
    wanted={(r['package'],r['description_md5']):r for r in rows}
    verified=set()
    for file in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/file):
            row=wanted.get((name,md5))
            if row and lines and lines[0].startswith('Description-en: '):
                if (lines[0].split(': ',1)[1],'\n'.join(lines[1:]))==(row['original_short'],row['original_long']):
                    verified.add((name,md5))
    eligible=[]
    for key in verified:
        row=wanted[key]
        if row.get('signed_release_sha256')==release_sha:
            eligible.append(row)
    if fingerprint!=(digest(BATCH),digest(QA),digest(author_path),digest(review_path)):
        raise ValueError('Semantic evidence changed during verification')
    proof=fingerprint[2:]
    db=connect(); changed=0
    try:
        db.execute('BEGIN IMMEDIATE')
        # Never reopen superseded, staged, or otherwise advanced revisions.
        eligible=[r for r in eligible if db.execute(
          "SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
          (r['package'],r['source_sha256'],candidate_sha(r))).fetchone()]
        if fingerprint!=(digest(BATCH),digest(QA),digest(author_path),digest(review_path)):
            raise ValueError('Semantic evidence changed before release')
        if apply:
            written=set(append_events([event(r,'source_comparison_resolved',
                f'Ubuntu {BATCH_ID}: exact local author and separate review verified '+' '.join(proof))
                for r in eligible]))
            for r in eligible:
                if (r['package'],r['source_sha256'],candidate_sha(r)) not in written:continue
                changed+=db.execute("""UPDATE jobs SET status='qa_pending',retry=0,evidence=?
                  WHERE package=? AND source=? AND candidate=? AND status='needs_check'""",
                  (json.dumps(dict(author_sha256=proof[0],review_sha256=proof[1])),
                   r['package'],r['source_sha256'],candidate_sha(r))).rowcount
            db.commit()
        else:db.rollback()
    except Exception:
        db.rollback();raise
    finally:db.close()
    return dict(eligible=len(eligible),released=changed,applied=apply)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch-id',choices=['002','003'],default='002')
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('hold')
    p=sub.add_parser('release')
    p.add_argument('--author',type=Path,required=True);p.add_argument('--review',type=Path,required=True)
    p.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    configure(args.batch_id)
    result=hold() if args.command=='hold' else release(args.author,args.review,args.apply)
    print(json.dumps(result))

if __name__=='__main__':main()
