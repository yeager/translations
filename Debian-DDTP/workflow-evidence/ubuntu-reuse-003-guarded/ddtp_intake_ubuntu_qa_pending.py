#!/usr/bin/env python3
"""Route clean hash-bound Ubuntu drafts to local semantic comparison only."""
import argparse
import collections
import hashlib
import json
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect, used_revisions, qa_row_usable, triage_accepted, source_held, text_key
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import blocked_revisions, revision_blocked
from ddtp_semantic_hold import semantic_hold
from ddtp_offline_ubuntu_candidates import file_sha

def candidates(batch, report, held_keys=None):
    raw=batch.read_bytes()
    qa=json.loads(report.read_text())
    if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA batch')
    checks={r['package']:r for r in qa['rows']}
    rows=json.loads(raw)
    if len(checks)!=len(qa['rows']) or len({r['package'] for r in rows})!=len(rows):
        raise ValueError('Duplicate package')
    if set(checks)!={r['package'] for r in rows}:
        raise ValueError('Incomplete QA coverage')
    blocked=blocked_revisions()
    accepted=[]; reasons=collections.Counter()
    for r in rows:
        source=sha(r['original_short'],r['original_long']); candidate=candidate_sha(r)
        if source!=r.get('source_sha256') or not qa_row_usable(checks[r['package']],source,candidate):
            reasons['qa_or_hash']+=1;continue
        if requires_scope_review(r['original_short'],r['original_long']) or RISK.search(r['original_short']+' '+r['original_long']):
            reasons['scope']+=1;continue
        if (structure_issues(r['original_long'],r['candidate_long']) or not triage_accepted(r)
            or source_held(r) or semantic_hold(r)):
            reasons['hold_or_structure']+=1;continue
        key=(r['package'],source,candidate)
        if revision_blocked(r,blocked) and (held_keys is None or key not in held_keys):
            reasons['hold_or_structure']+=1;continue
        if held_keys is not None and (key not in held_keys or key not in blocked):
            reasons['missing_exact_hold']+=1;continue
        try: validate(dict(r,language_checked=True))  # format validation only
        except ValueError as exc:
            reasons['format_or_surface']+=1;continue
        accepted.append(r)
    return accepted,reasons

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch',type=Path);parser.add_argument('report',type=Path)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--held-batch',choices=['002','003'],
                        help='Route only exact held originals to needs_check')
    args=parser.parse_args()
    verify_indexes()
    release=file_sha(INDEX/'InRelease')
    held_keys=None
    if args.held_batch:
        import ddtp_ubuntu_reuse_hold as hold
        hold.configure(args.held_batch)
        if args.batch.resolve()!=hold.BATCH or args.report.resolve()!=hold.QA:
            parser.error('Held batch paths do not match')
        originals,_=hold.original_rows()
        held_keys={(r['package'],r['source_sha256'],candidate_sha(r)) for r in originals}
    rows,reasons=candidates(args.batch,args.report,held_keys)
    rows=[r for r in rows if r.get('signed_release_sha256')==release]
    wanted={(r['package'],r['description_md5']):r for r in rows}
    verified=set()
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            r=wanted.get((name,md5))
            if r and lines and lines[0].startswith('Description-en: '):
                if (lines[0].split(': ',1)[1],'\n'.join(lines[1:]))==(r['original_short'],r['original_long']):
                    verified.add((name,md5))
    db=connect()
    try:
        db.execute('BEGIN IMMEDIATE')
        used=used_revisions(db,release)
        from ddtp_source_identity import source_identity
        selected=[]
        for r in rows:
            name=r['package'];source=r['source_sha256']; identity=source_identity(r)
            if (name,r['description_md5']) not in verified:
                reasons['not_signed_exact']+=1;continue
            if (name,source) in used or (identity and (name,identity) in used):
                reasons['already_used']+=1;continue
            selected.append(r)
            used.add((name,source))
            if identity:used.add((name,identity))
        if args.apply:
            for r in selected:
                evidence=dict(qa_report=str(args.report.resolve()),qa_warnings=[],
                    qa_report_sha256=file_sha(args.report),batch_sha256=file_sha(args.batch),
                    semantic_review='pending',provenance='Ubuntu exact-source draft; no approval')
                db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)',
                    (r['package'],r['source_sha256'],candidate_sha(r),r['popcon_rank'],release,
                     json.dumps(r,ensure_ascii=False),'needs_check' if args.held_batch else 'model_pending',
                     json.dumps(evidence,ensure_ascii=False)))
            db.commit()
        else: db.rollback()
    except Exception:
        db.rollback();raise
    finally:db.close()
    print(json.dumps(dict(mode='applied' if args.apply else 'dry_run',eligible=len(selected),
                          exclusions=dict(reasons),live_writes=False),ensure_ascii=False))

if __name__=='__main__':main()
