#!/usr/bin/env python3
"""Accept four exact, independently reviewed literal QA false positives locally.

No global lint suppression and no DDTSS writes. Any changed source, candidate,
warning, report, queue revision or signed release is a hard hold.
"""
import argparse
import json
import subprocess
import time
from pathlib import Path

from ddtp_agent_review_evidence import verified_finding
from ddtp_bind_model_pending_review import current_signed, digest
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_replace_legacy_held import previous_finding
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_send_parallel import validate
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

EXPECTED = {
    'lsp-plugins-lv2': (('forbidden-term','short'),('forbidden-term','paragraph-1')),
    'python3-fastjsonschema': (('date-format','short'),),
    'lximage-qt': (('forbidden-term','paragraph-1'),),
    'rng-tools-debian': (('number-range-dash','paragraph-2'),),
}
LITERALS = {
    'lsp-plugins-lv2': ('Linux Studio Plugins',),
    'python3-fastjsonschema': ('04/06/07',),
    'lximage-qt': ('qt6-image-formats-plugins',),
    'rng-tools-debian': ('FIPS 140-2', '2002-10-10'),
}
TOOLS = {'svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology'}


def warnings_for(row, check):
    name = row['package']
    if name not in EXPECTED or check.get('lint_errors') or not check.get('all_five_reports_current'):
        raise ValueError('Unapproved warning row: '+name)
    warnings = check.get('lint_warnings') or []
    if tuple((w.get('rule'),w.get('field')) for w in warnings) != EXPECTED[name]:
        raise ValueError('Changed warning set: '+name)
    original = row['original_short']+'\n'+row['original_long']
    candidate = row['candidate_short']+'\n'+row['candidate_long']
    if any(literal not in original or literal not in candidate for literal in LITERALS[name]):
        raise ValueError('Required literal changed: '+name)
    if (row.get('source_sha256') != sha(row['original_short'],row['original_long'])
            or check.get('source_sha256') != row['source_sha256']
            or check.get('candidate_sha256') != candidate_sha(row)
            or structure_issues(row['original_long'],row['candidate_long'])
            or triage(row)['issues'] or source_held(row)
            or requires_scope_review(row['original_short'],row['original_long'])
            or RISK.search(original)):
        raise ValueError('Source, scope or candidate mismatch: '+name)
    validate(row)
    return warnings


def verify_reports(batch, qa_path, author_path, review_path):
    rows = json.loads(batch.read_text())
    qa = json.loads(qa_path.read_text())
    author = json.loads(author_path.read_text())
    review = json.loads(review_path.read_text())
    if (len(rows)!=4 or {r['package'] for r in rows}!=set(EXPECTED)
            or qa.get('batch_sha256')!=digest(batch)
            or qa.get('all_five_reports_current')!=4
            or qa.get('lint_errors') or qa.get('lint_warnings')!=5
            or set(qa.get('tools',[]))!=TOOLS
            or author.get('batch_sha256')!=digest(batch)
            or author.get('qa_sha256')!=digest(qa_path)
            or author.get('batch')!=batch.name
            or author.get('reviewer')!='author-manual-source-and-warning-comparison'
            or author.get('signed_source_verified') is not True
            or review.get('batch_sha256')!=digest(batch)
            or review.get('qa_sha256')!=digest(qa_path)
            or review.get('batch')!=batch.name
            or review.get('qa_report')!=qa_path.name
            or review.get('reviewer')!='separate-agent-malin-role'
            or review.get('scope')!='local only; no DDTSS account votes or publication asserted'
            or review.get('signed_source_verified') is not True):
        raise ValueError('Stale or incomplete literal exception reports')
    from linta_ddtp_batch import LINTER
    revision = subprocess.check_output(['git','-C',str(LINTER.parent),
                                        'rev-parse','HEAD'],text=True).strip()
    if qa.get('linter_revision')!=revision:
        raise ValueError('Stale linter revision')
    checks = {r['package']:r for r in qa['rows']}
    authors = {r['package']:r for r in author['rows']}
    findings = {r['package']:r for r in review['rows']}
    if (any(len(x)!=4 for x in (checks,authors,findings))
            or any(len(x)!=4 for x in (qa['rows'],author['rows'],review['rows']))):
        raise ValueError('Incomplete per-row evidence')
    for row in rows:
        name,source,candidate = row['package'],row['source_sha256'],candidate_sha(row)
        warnings=warnings_for(row,checks[name])
        a,f=authors[name],findings[name]
        expected=list(EXPECTED[name])
        if (a.get('source_sha256')!=source or a.get('candidate_sha256')!=candidate
                or a.get('finding')!='semantically_equivalent'
                or a.get('warning_verdict')!='literal_false_positive'
                or [tuple(x) for x in a.get('warning_rules',[])]!=expected
                or not isinstance(a.get('note'),str) or not a['note'].strip()
                or f.get('source_sha256')!=source or f.get('candidate_sha256')!=candidate
                or f.get('verdict')!='equivalent'
                or f.get('warning_verdict')!='literal_false_positive'
                or not isinstance(f.get('note'),str) or not f['note'].strip()):
            raise ValueError('Incomplete independent warning verdict: '+name)
        if not warnings:
            raise ValueError('No exact warning to review: '+name)
    return rows,checks,authors,findings


def accept(db,rows,checks,authors,findings,qa_path,author_path,review_path,
           previous_reports,release,published,*,apply=False):
    actions=[]
    db.execute('BEGIN IMMEDIATE')
    try:
        for row in rows:
            name,source,candidate=row['package'],row['source_sha256'],candidate_sha(row)
            old_candidate=row['previous_candidate_sha256']
            active=db.execute("SELECT candidate,item,evidence,status FROM jobs WHERE package=? "
                              "AND source=? AND status<>'superseded'",(name,source)).fetchall()
            if (len(active)!=1 or active[0][0]!=old_candidate
                    or active[0][3]!='needs_check' or row['description_md5'] in published
                    or revision_blocked(row,blocked_revisions())):
                raise ValueError('Changed or published predecessor: '+name)
            _,old_raw,evidence_raw,_=active[0]
            old_item=json.loads(old_raw);old_evidence=json.loads(evidence_raw or '{}')
            if (old_item.get('source_sha256')!=source
                    or sha(old_item['original_short'],old_item['original_long'])!=source
                    or candidate_sha(old_item)!=old_candidate
                    or old_item.get('description_md5')!=row['description_md5']
                    or old_item.get('live_source_checked')
                    or old_evidence.get('status')!='local_assistant_compared'
                    or old_evidence.get('candidate_sha256')!=old_candidate
                    or old_evidence.get('source_sha256')!=source
                    or old_evidence.get('independent_account_review') is not False):
                raise ValueError('Predecessor is not exact unlive hold: '+name)
            if previous_finding(row,previous_reports,old_item,old_evidence)['verdict']!='equivalent':
                raise ValueError('Old semantic comparison not equivalent: '+name)
            if old_candidate!=candidate and db.execute(
                    'SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                    (name,source,candidate)).fetchone():
                raise ValueError('New revision already exists: '+name)
            item={k:row[k] for k in ('package','description_md5','original_short','original_long',
                  'source_sha256','popcon_rank','candidate_short','candidate_long')}
            item.update(description_id=row.get('description_id'),advisory_only=True,
                        signed_release_sha256=release,live_source_checked=False,
                        language_checked=False,second_pass_checked=False,
                        local_comparison_report=author_path.name,
                        local_comparison_sha256=digest(author_path),
                        separate_local_review_report=review_path.name,
                        separate_local_review_sha256=digest(review_path),
                        separate_local_review_note=findings[name]['note'])
            exception=dict(batch_sha256=digest(qa_path.with_name(qa_path.name.replace('-alla-granskningar.json','.json'))),
                           qa_report=qa_path.name,qa_sha256=digest(qa_path),
                           author_report=author_path.name,author_sha256=digest(author_path),
                           independent_report=review_path.name,independent_sha256=digest(review_path),
                           warnings=checks[name]['lint_warnings'],
                           reason=authors[name]['note'])
            entry=dict(package=name,source_sha256=source,candidate_sha256=candidate,item=item,
                       status='local_assistant_compared',protocol=None,
                       independent_account_review=False,manual_note=authors[name]['note'],
                       compared_at=time.time(),local_comparison_report_sha256=digest(author_path),
                       separate_local_comparison=dict(method='separate_local_agent',
                           report=review_path.name,report_sha256=digest(review_path),
                           timestamp=time.time(),passed=True,independent_account_review=False),
                       qa_literal_exception=exception)
            if apply:
                if old_candidate==candidate:
                    changed=db.execute('UPDATE jobs SET status=?,item=?,evidence=?,release=?,retry=0 '
                        'WHERE package=? AND source=? AND candidate=? AND status=? AND item IS ? AND evidence IS ?',
                        ('assistant_compared',json.dumps(item,ensure_ascii=False),
                         json.dumps(entry,ensure_ascii=False),release,name,source,candidate,
                         'needs_check',old_raw,evidence_raw)).rowcount
                    if changed!=1:raise RuntimeError('Exact candidate CAS failed: '+name)
                else:
                    changed=db.execute('UPDATE jobs SET status=? WHERE package=? AND source=? '
                        'AND candidate=? AND status=? AND item IS ? AND evidence IS ?',
                        ('superseded',name,source,old_candidate,'needs_check',old_raw,evidence_raw)).rowcount
                    if changed!=1:raise RuntimeError('Predecessor CAS failed: '+name)
                    db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) '
                        'VALUES(?,?,?,?,?,?,?,?)',(name,source,candidate,row['popcon_rank'],release,
                        json.dumps(item,ensure_ascii=False),'assistant_compared',
                        json.dumps(entry,ensure_ascii=False)))
            actions.append((name,'accepted_locally' if apply else 'would_accept_locally'))
        if apply:db.commit()
        else:db.rollback()
    except Exception:
        db.rollback()
        raise
    return actions


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('batch','qa','author','independent'):
        ap.add_argument(name,type=Path)
    ap.add_argument('--previous-review',type=Path,action='append',required=True)
    ap.add_argument('--apply',action='store_true')
    args=ap.parse_args()
    rows,checks,authors,findings=verify_reports(args.batch,args.qa,args.author,args.independent)
    verify_indexes();release=digest(INDEX/'InRelease');current_signed(args.batch,release)
    published={md5 for md5,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    db=connect()
    try:
        actions=accept(db,rows,checks,authors,findings,args.qa,args.author,args.independent,
                       args.previous_review,release,published,apply=args.apply)
    finally:db.close()
    print(json.dumps({'applied':args.apply,'actions':actions},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
