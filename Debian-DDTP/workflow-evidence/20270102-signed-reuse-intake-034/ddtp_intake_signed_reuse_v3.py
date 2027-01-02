#!/usr/bin/env python3
"""Stage separately compared v3 corrections for ordinary offline QA only."""
import hashlib
import json

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_semantic_hold import semantic_hold
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

BATCH = ROOT / 'DDTP-exact-signed-reuse-corrections-002-v3.json'
QA = BATCH.with_name(BATCH.stem + '-alla-granskningar.json')
REPORT = BATCH.with_name(BATCH.stem + '-comparison.json')


def eligible_rows(batch, qa_path, report_path):
    batch_hash = hashlib.sha256(batch.read_bytes()).hexdigest()
    qa_hash = hashlib.sha256(qa_path.read_bytes()).hexdigest()
    qa = json.loads(qa_path.read_text())
    report = json.loads(report_path.read_text())
    if (qa.get('batch_sha256') != batch_hash or report.get('batch_sha256') != batch_hash
        or report.get('qa_sha256') != qa_hash or report.get('signed_source_verified') is not True):
        raise ValueError('Stale or unverified comparison')
    checks = {r['package']: r for r in qa['rows']}
    findings = {r['package']: r for r in report['rows']}
    if len(checks) != len(qa['rows']) or len(findings) != len(report['rows']):
        raise ValueError('Duplicate QA or comparison')
    for row in json.loads(batch.read_text()):
        name = row['package']
        q, finding = checks[name], findings[name]
        source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
        if (row.get('source_sha256') != source or row.get('candidate_sha256') != candidate
            or q.get('source_sha256') != source or q.get('candidate_sha256') != candidate
            or not q.get('all_five_reports_current') or q.get('lint_errors') or q.get('lint_warnings')
            or finding.get('source_sha256') != source or finding.get('candidate_sha256') != candidate
            or finding.get('finding') != 'semantically_equivalent'
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])
            or structure_issues(row['original_long'], row['candidate_long'])
            or triage(row)['issues'] or semantic_hold(row) or source_held(row)):
            continue
        yield dict(row, description_id=None, reuse_comparison_report=report_path.name,
                   reuse_comparison_sha256=hashlib.sha256(report_path.read_bytes()).hexdigest(),
                   live_source_checked=False, language_checked=False,
                   second_pass_checked=False, advisory_only=True)


def main():
    verify_indexes()
    release = hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
    candidates = list(eligible_rows(BATCH, QA, REPORT))
    wanted = {(r['package'], r['description_md5']): r for r in candidates}
    verified = set()
    for file in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(INDEX / file):
            row = wanted.get((package, md5))
            if row and lines[0].startswith('Description-en: '):
                short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
                if (hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5
                    and (short, long) == (row['original_short'], row['original_long'])):
                    verified.add((package, md5))
    blocked = blocked_revisions()
    db = connect()
    count = 0
    with db:
        db.execute('BEGIN IMMEDIATE')
        for key in sorted(verified):
            row = wanted[key]
            name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
            if revision_blocked(row, blocked) or db.execute(
                'SELECT 1 FROM jobs WHERE package=? AND source=? LIMIT 1', (name, source)).fetchone():
                continue
            row['signed_release_sha256'] = release
            db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
                       (name, source, candidate, row['popcon_rank'], release,
                        json.dumps(row, ensure_ascii=False), 'qa_pending'))
            count += 1
    db.close()
    print('Queued', count, 'corrected signed-reuse drafts for normal QA and model comparison')


if __name__ == '__main__':
    main()
