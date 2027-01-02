#!/usr/bin/env python3
"""Replace exact unlive legacy needs_check revisions after two new local reviews.

Local queue only. This never writes to DDTSS or asserts account approvals.
"""
import argparse
import json
import subprocess
from pathlib import Path

from ddtp_agent_review_evidence import verified_finding
from ddtp_bind_model_pending_review import current_signed, digest
from ddtp_bind_separate_local_review import validate_binding, review_fields
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_intake_corrected_081 import eligible
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha


def previous_finding(row, previous_reports, old_item, old_evidence):
    name, source, candidate = row['package'], row['source_sha256'], row['previous_candidate_sha256']
    matches = []
    for path in previous_reports:
        report = json.loads(path.read_text())
        batch = ROOT / report['batch']
        qa = ROOT / report['qa_report']
        if (path.parent.resolve() != ROOT.resolve()
                or batch.parent.resolve() != ROOT.resolve()
                or qa.parent.resolve() != ROOT.resolve()
                or digest(batch) != report['batch_sha256']
                or digest(qa) != report['qa_sha256']):
            raise ValueError('Stale predecessor report: '+path.name)
        finding = verified_finding(path.name, digest(path), old_item, source, candidate, ROOT)
        if finding and finding['verdict'] in ('incorrect', 'equivalent'):
            matches.append((path, finding))
    separate = old_evidence.get('separate_local_comparison') or {}
    if (len(matches) != 1 or separate.get('method') != 'separate_local_agent'
            or separate.get('report') != matches[0][0].name
            or separate.get('report_sha256') != digest(matches[0][0])
            or separate.get('passed') is not (matches[0][1]['verdict'] == 'equivalent')
            or separate.get('independent_account_review') is not False):
        raise ValueError('Old incorrect review not exactly bound: '+name)
    if matches[0][1]['verdict'] == 'equivalent':
        hold = old_evidence.get('local_qa_hold') or {}
        qa_path = ROOT / hold.get('report', '')
        if (qa_path.parent.resolve() != ROOT.resolve() or not qa_path.is_file()
                or hold.get('report_sha256') != digest(qa_path)
                or hold.get('report') != matches[0][0].stem.replace('malin-independent-legacy-',
                   'DDTP-legacy-independent-') + '-alla-granskningar.json'):
            raise ValueError('Missing exact old QA warning hold: '+name)
        old_qa = json.loads(qa_path.read_text())
        checks = [r for r in old_qa['rows'] if r['package'] == name]
        if (len(checks) != 1 or checks[0].get('source_sha256') != source
                or checks[0].get('candidate_sha256') != candidate
                or not checks[0].get('lint_warnings')
                or checks[0]['lint_warnings'] != hold.get('warnings')):
            raise ValueError('Old QA warning mismatch: '+name)
    return matches[0][1]


def replace(db, rows, findings, qa, review, comparison, previous_reports, release,
            published, *, apply=False):
    actions = []
    db.execute('BEGIN IMMEDIATE')
    try:
        for row in rows:
            name, source, new_candidate = row['package'], row['source_sha256'], candidate_sha(row)
            old_candidate = row['previous_candidate_sha256']
            active = db.execute("SELECT candidate,item,evidence,status FROM jobs WHERE package=? "
                                "AND source=? AND status<>'superseded'", (name, source)).fetchall()
            if (len(active) != 1 or active[0][0] != old_candidate
                    or active[0][3] != 'needs_check' or old_candidate == new_candidate
                    or db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                                  (name, source, new_candidate)).fetchone()
                    or row['description_md5'] in published):
                raise ValueError('Old revision changed, competing, duplicate or published: '+name)
            _, old_raw, evidence_raw, _ = active[0]
            old_item = json.loads(old_raw)
            old_evidence = json.loads(evidence_raw or '{}')
            if (old_item.get('source_sha256') != source
                    or sha(old_item['original_short'], old_item['original_long']) != source
                    or candidate_sha(old_item) != old_candidate
                    or old_item['original_short'] != row['original_short']
                    or old_item['original_long'] != row['original_long']
                    or old_item.get('description_md5') != row.get('description_md5')
                    or old_item.get('live_source_checked')
                    or old_evidence.get('status') != 'local_assistant_compared'
                    or old_evidence.get('independent_account_review') is not False
                    or old_evidence.get('candidate_sha256') != old_candidate
                    or old_evidence.get('source_sha256') != source):
                raise ValueError('Old revision not an exact unlive hold: '+name)
            previous_finding(row, previous_reports, old_item, old_evidence)
            item = {k: row[k] for k in ('package', 'description_md5', 'original_short',
                    'original_long', 'source_sha256', 'popcon_rank', 'candidate_short',
                    'candidate_long')}
            item.update(description_id=row.get('description_id'),
                        local_comparison_report=comparison.name,
                        local_comparison_sha256=digest(comparison),
                        signed_release_sha256=release,
                        advisory_only=True, language_checked=False,
                        second_pass_checked=False, live_source_checked=False,
                        **review_fields(review, findings[name]))
            if apply:
                changed = db.execute('UPDATE jobs SET status=? WHERE package=? AND source=? '
                                     'AND candidate=? AND status=? AND item IS ? AND evidence IS ?',
                                     ('superseded', name, source, old_candidate,
                                      'needs_check', old_raw, evidence_raw)).rowcount
                if changed != 1:
                    raise RuntimeError('Old revision CAS failed: '+name)
                db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status) '
                           'VALUES(?,?,?,?,?,?,?)', (name, source, new_candidate,
                            row['popcon_rank'], release, json.dumps(item, ensure_ascii=False),
                            'qa_pending'))
            actions.append((name, 'replaced' if apply else 'would_replace'))
        if apply:
            db.commit()
        else:
            db.rollback()
    except Exception:
        db.rollback()
        raise
    return actions


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('batch', 'qa', 'review', 'comparison'):
        ap.add_argument(name, type=Path)
    ap.add_argument('--previous-review', type=Path, action='append', required=True)
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()
    rows = list(eligible(args.batch, args.qa, args.comparison))
    if len(rows) != len(json.loads(args.batch.read_text())):
        raise ValueError('Incomplete author comparison')
    findings = validate_binding(json.loads(args.review.read_text()), digest(args.batch),
                                digest(args.qa), rows)
    report = json.loads(args.qa.read_text())
    from linta_ddtp_batch import LINTER
    revision = subprocess.check_output(['git', '-C', str(LINTER.parent),
                                        'rev-parse', 'HEAD'], text=True).strip()
    if (report.get('linter_revision') != revision or set(report.get('tools', [])) !=
            {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}):
        raise ValueError('Stale or incomplete five-tool QA')
    for row in rows:
        if not row.get('previous_candidate_sha256'):
            raise ValueError('Missing exact predecessor: '+row['package'])
    verify_indexes()
    release = digest(INDEX/'InRelease')
    current_signed(args.batch, release)
    published = {md5 for md5, _, _ in descriptions(INDEX/'Translation-sv.bz2')}
    db = connect()
    try:
        actions = replace(db, rows, findings, args.qa, args.review, args.comparison,
                          args.previous_review, release, published, apply=args.apply)
    finally:
        db.close()
    print(json.dumps({'applied': args.apply, 'actions': actions}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
