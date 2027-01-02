#!/usr/bin/env python3
"""Queue exact signed-source corrections after local comparison and five-tool QA."""
import argparse
import hashlib
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_advisory_triage import triage
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions
from ddtp_send_parallel import validate

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def can_replace_held(existing, previous, candidate):
    return (len(existing)==1 and bool(previous) and previous!=candidate
            and existing[0][0]==previous
            and existing[0][1] in ('manual_required','needs_check'))

def eligible(batch, qa_path, comparison):
    qa=json.loads(qa_path.read_text())
    review=json.loads(comparison.read_text())
    if review.get('comparison')=='passed' and review.get('five_tool_reports_current'):
        # Single-draft comparison format. The caller also checks the exact
        # English source against the signed index before inserting anything.
        if review.get('lint_errors') or review.get('lint_warnings') or not review.get('reviewer'):
            raise ValueError('Unverified single-draft comparison')
        review=dict(review,qa_sha256=review.get('qa_report_sha256'),
                    signed_source_verified=True,
                    rows=[dict(review,finding='semantically_equivalent')])
    if (qa.get('batch_sha256')!=digest(batch) or review.get('batch_sha256')!=digest(batch)
        or review.get('qa_sha256')!=digest(qa_path) or not review.get('signed_source_verified')):
        raise ValueError('Stale or unverified comparison')
    checks={r['package']:r for r in qa['rows']}
    findings={r['package']:r for r in review['rows']}
    for row in json.loads(batch.read_text()):
        name=row['package']
        q=checks.get(name,{})
        finding=findings.get(name,{})
        source=sha(row['original_short'],row['original_long'])
        candidate=candidate_sha(row)
        if (row.get('source_sha256')!=source or row.get('candidate_sha256',candidate)!=candidate
            or q.get('source_sha256')!=source or q.get('candidate_sha256')!=candidate
            or not q.get('all_five_reports_current') or q.get('lint_errors') or q.get('lint_warnings')
            or finding.get('source_sha256')!=source or finding.get('candidate_sha256')!=candidate
            or finding.get('finding')!='semantically_equivalent'
            or requires_scope_review(row['original_short'],row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])
            or structure_issues(row['original_long'],row['candidate_long'])
            or triage(row)['issues'] or source_held(row)):
            continue
        try:
            validate(dict(row,language_checked=True))
        except ValueError:
            continue
        yield dict(row,local_comparison_report=comparison.name,
                   local_comparison_sha256=digest(comparison),advisory_only=True,
                   language_checked=False,second_pass_checked=False,live_source_checked=False)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch',type=Path,default=ROOT/'DDTP-081-corrected-drafts.json')
    parser.add_argument('--qa',type=Path,default=ROOT/'DDTP-081-corrected-drafts-alla-granskningar.json')
    parser.add_argument('--comparison',type=Path,default=ROOT/'DDTP-081-corrected-comparison.json')
    parser.add_argument('--separate-review',type=Path,
                        help='Require and bind this exact separate local review before intake')
    parser.add_argument('--replace-format-held-from',type=Path)
    args=parser.parse_args()
    batch,qa,report=args.batch,args.qa,args.comparison
    verify_indexes()
    rows=list(eligible(batch,qa,report))
    separate_findings={}
    if args.separate_review:
        from ddtp_bind_separate_local_review import verified_binding
        rows,separate_findings=verified_binding(batch,qa,args.separate_review,report)
    wanted={(r['package'],r['description_md5']):r for r in rows}
    verified=set()
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            r=wanted.get((name,md5))
            if r and lines and lines[0].startswith('Description-en: '):
                short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
                if ((short,long)==(r['original_short'],r['original_long'])
                    and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5):
                    verified.add((name,md5))
    release=digest(INDEX/'InRelease')
    blocked=blocked_revisions()
    prior={}
    if args.replace_format_held_from:
        prior={(r['package'],r['source_sha256']):candidate_sha(r)
               for r in json.loads(args.replace_format_held_from.read_text())}
    db=connect()
    count=0
    with db:
        for key in sorted(verified):
            r=wanted[key]
            name,source,candidate=r['package'],r['source_sha256'],candidate_sha(r)
            if revision_blocked(r,blocked):
                continue
            existing=db.execute("SELECT candidate,status,evidence FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                                (name,source)).fetchall()
            # Superseded revisions retain their unique key for audit. Never
            # recreate or silently revive an already retired candidate.
            if db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?",
                          (name,source,candidate)).fetchone() and not any(
                              old[0]==candidate for old in existing):
                continue
            previous=r.get('previous_candidate_sha256')
            replace=can_replace_held(existing,previous,candidate)
            if (not replace and len(existing)==1 and existing[0][1]=='needs_check'
                and prior.get((name,source))==existing[0][0] and existing[0][0]!=candidate and existing[0][2]
                and json.loads(existing[0][2]).get('format_problem')):
                previous=existing[0][0]
                replace=True
            # A decoder draft can have been registered as a hold before its
            # separate comparison. Only advance that exact revision and batch.
            if existing and not replace and not (len(existing)==1 and existing[0][0]==candidate
                and existing[0][1]=='needs_check' and existing[0][2]
                and json.loads(existing[0][2]).get('batch_sha256')==digest(batch)):
                continue
            item={k:r[k] for k in ('package','description_md5','original_short',
                'original_long','source_sha256','popcon_rank','candidate_short','candidate_long',
                'local_comparison_report','local_comparison_sha256','advisory_only',
                'language_checked','second_pass_checked','live_source_checked')}
            item['description_id']=r.get('description_id')
            item['signed_release_sha256']=release
            if args.separate_review:
                from ddtp_bind_separate_local_review import review_fields
                item.update(review_fields(args.separate_review,separate_findings[name]))
            if existing:
                if replace:
                    changed=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('manual_required','needs_check')",
                                       (name,source,previous)).rowcount
                    if changed!=1:raise RuntimeError('Held revision changed')
                    db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
                        (name,source,candidate,r['popcon_rank'],release,json.dumps(item,ensure_ascii=False),'qa_pending'))
                    count+=1
                    continue
                db.execute("UPDATE jobs SET item=?,status='qa_pending',evidence=NULL,retry=0 WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
                           (json.dumps(item,ensure_ascii=False),name,source,candidate))
            else:
                db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
                    (name,source,candidate,r['popcon_rank'],release,json.dumps(item,ensure_ascii=False),'qa_pending'))
            count+=1
    db.close()
    print('Queued',count,'signed-source corrected drafts for normal QA')

if __name__=='__main__':
    main()
