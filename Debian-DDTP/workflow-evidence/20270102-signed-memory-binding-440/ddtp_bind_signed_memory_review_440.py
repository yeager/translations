#!/usr/bin/env python3
"""Bind fresh separate local review before releasing the two held 440 drafts."""
import hashlib,json
from ddtp_intake_signed_memory_440 import BATCH,QA,COMPARISON
from ddtp_intake_corrected_081 import eligible
from ddtp_offline_review import ROOT,connect
from ddtp_queue_correct_worker import candidate_sha,sha

REPORT=ROOT/'malin-independent-440-v2.json'
NAMES={'libkf6dbusaddons-data','libkf6codecs-data'}

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verified_rows():
    report=json.loads(REPORT.read_text())
    if (report.get('batch_sha256')!=digest(BATCH) or report.get('qa_sha256')!=digest(QA)
        or report.get('reviewer')!='separate-agent-malin-role'
        or report.get('signed_source_verified') is not True):
        raise ValueError('Stale or unverified separate review')
    findings={r['package']:r for r in report['rows']}
    rows=list(eligible(BATCH,QA,COMPARISON))
    if len(rows)!=len(findings) or len(findings)!=len(report['rows']):
        raise ValueError('Incomplete separate review')
    for row in rows:
        f=findings[row['package']]
        if (f.get('source_sha256')!=sha(row['original_short'],row['original_long'])
            or f.get('candidate_sha256')!=candidate_sha(row)
            or f.get('verdict')!='equivalent' or not f.get('note')):
            raise ValueError('Separate review mismatch')
    return {r['package']:(r,findings[r['package']]) for r in rows}

def main():
    verified=verified_rows()
    db=connect()
    released=[]
    try:
        db.execute('BEGIN IMMEDIATE')
        for name in sorted(NAMES):
            row,finding=verified[name]
            key=(name,row['source_sha256'],candidate_sha(row))
            current=db.execute('SELECT status,item FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
            if not current or current[0]!='needs_check':
                raise ValueError('Exact held row changed: '+name)
            item=json.loads(current[1])
            if candidate_sha(item)!=key[2] or sha(item['original_short'],item['original_long'])!=key[1]:
                raise ValueError('Stored candidate changed: '+name)
            item.update(separate_local_review_report=REPORT.name,
                        separate_local_review_sha256=digest(REPORT),
                        separate_local_review_note=finding['note'])
            changed=db.execute("UPDATE jobs SET status='qa_pending',item=?,evidence=NULL,retry=0 WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
                               (json.dumps(item,ensure_ascii=False),*key)).rowcount
            if changed!=1:raise RuntimeError('Held row changed')
            released.append(name)
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
    print(json.dumps(dict(released=released,review=REPORT.name,review_sha256=digest(REPORT)),indent=2))

if __name__=='__main__':
    main()
