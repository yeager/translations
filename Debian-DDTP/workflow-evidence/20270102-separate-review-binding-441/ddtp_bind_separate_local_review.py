#!/usr/bin/env python3
"""Bind a verified separate local review to exact qa_pending rows only."""
import argparse,hashlib,json
from pathlib import Path
from ddtp_intake_corrected_081 import eligible
from ddtp_offline_review import connect
from ddtp_queue_correct_worker import candidate_sha,sha

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate_binding(report, batch_hash, qa_hash, rows):
    if (report.get('batch_sha256')!=batch_hash or report.get('qa_sha256')!=qa_hash
        or report.get('reviewer')!='separate-agent-malin-role'
        or report.get('signed_source_verified') is not True):
        raise ValueError('Stale or unverified separate review')
    findings={r['package']:r for r in report['rows']}
    if len(findings)!=len(rows) or len(findings)!=len(report['rows']):
        raise ValueError('Incomplete separate review')
    for row in rows:
        f=findings.get(row['package'],{})
        if (f.get('source_sha256')!=sha(row['original_short'],row['original_long'])
            or f.get('candidate_sha256')!=candidate_sha(row)
            or f.get('verdict')!='equivalent' or not f.get('note')):
            raise ValueError('Separate review mismatch: '+row['package'])
    return findings

def can_bind(status):
    return status=='qa_pending'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('batch','qa','review','comparison'):
        parser.add_argument(arg,type=Path)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    rows=list(eligible(args.batch,args.qa,args.comparison))
    if len(rows)!=len(json.loads(args.batch.read_text())):
        raise ValueError('Incomplete local comparison')
    findings=validate_binding(json.loads(args.review.read_text()),digest(args.batch),digest(args.qa),rows)
    comparison=json.loads(args.comparison.read_text())
    notes={r['package']:r.get('note') for r in comparison['rows']}
    if any(notes.get(n)!=f['note'] for n,f in findings.items()):
        raise ValueError('Comparison must contain the separate review notes')
    db=connect()
    actions=[]
    try:
        db.execute('BEGIN IMMEDIATE')
        for row in rows:
            name,source,candidate=row['package'],row['source_sha256'],candidate_sha(row)
            key=(name,source,candidate)
            current=db.execute('SELECT status,item FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
            if not current or not can_bind(current[0]):
                actions.append(dict(package=name,action='preserved',status=current[0] if current else 'missing'))
                continue
            item=json.loads(current[1])
            if (candidate_sha(item)!=candidate or sha(item['original_short'],item['original_long'])!=source):
                raise ValueError('Stored candidate changed: '+name)
            item.update(local_comparison_report=args.comparison.name,
                        local_comparison_sha256=digest(args.comparison),
                        separate_local_review_report=args.review.name,
                        separate_local_review_sha256=digest(args.review),
                        separate_local_review_note=findings[name]['note'])
            if args.apply:
                changed=db.execute("UPDATE jobs SET item=? WHERE package=? AND source=? AND candidate=? AND status='qa_pending'",
                                   (json.dumps(item,ensure_ascii=False),*key)).rowcount
                if changed!=1:raise RuntimeError('Row changed: '+name)
            actions.append(dict(package=name,action='bound' if args.apply else 'would_bind'))
        if args.apply:db.commit()
        else:db.rollback()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
    print(json.dumps(dict(applied=args.apply,review=args.review.name,review_sha256=digest(args.review),
                          actions=actions),ensure_ascii=False,indent=2))

if __name__=='__main__':main()
