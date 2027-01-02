#!/usr/bin/env python3
"""Queue separately reviewed signed-reuse drafts for ordinary offline QA."""
import hashlib
import json
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_semantic_hold import semantic_hold
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

BATCH = ROOT / 'DDTP-exact-signed-reuse-002.json'
REPORTS = ('DDTP-exact-signed-reuse-002-first39-findings.json',
           'DDTP-exact-signed-reuse-002-comparison-last39.json')


def eligible_rows(batch, qa_path, reports):
    raw = batch.read_bytes()
    batch_hash = hashlib.sha256(raw).hexdigest()
    qa = json.loads(qa_path.read_text())
    if qa.get('batch_sha256') != batch_hash:
        raise ValueError('Stale QA')
    checks = {r['package']: r for r in qa['rows']}
    findings = {}
    for path in reports:
        report = json.loads(path.read_text())
        if report['batch_sha256'] != batch_hash:
            raise ValueError('Stale comparison')
        if report.get('qa_sha256') and report['qa_sha256'] != hashlib.sha256(qa_path.read_bytes()).hexdigest():
            raise ValueError('Stale comparison QA')
        for r in report['rows']:
            if r['package'] in findings:
                raise ValueError('Duplicate comparison')
            findings[r['package']] = (r, path)
    for row in json.loads(raw):
        name = row['package']
        finding, path = findings[name]
        q = checks[name]
        source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
        if (row['source_sha256'] != source or q['source_sha256'] != source
            or q['candidate_sha256'] != candidate or not q['all_five_reports_current']
            or q['lint_errors'] or q['lint_warnings']
            or finding.get('source_sha256') != source or finding.get('candidate_sha256') != candidate
            or not (finding.get('signed_provenance_verified') or finding.get('signed_donor_provenance_verified'))
            or not (finding.get('status') in ('no_material_issue_identified', 'optional_clarification')
                    or finding.get('finding') == 'semantically_equivalent')
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])
            or structure_issues(row['original_long'], row['candidate_long'])
            or triage(row)['issues'] or semantic_hold(row) or source_held(row)):
            continue
        yield dict(row, description_id=None, reuse_comparison_report=path.name,
                   reuse_comparison_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                   live_source_checked=False, language_checked=False,
                   second_pass_checked=False, advisory_only=True)


def main():
    verify_indexes()
    release = hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
    candidates = list(eligible_rows(BATCH, BATCH.with_name(BATCH.stem+'-alla-granskningar.json'),
                                    [ROOT / p for p in REPORTS]))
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
        for key in verified:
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
    print('Queued', count, 'exact signed-reuse drafts for normal QA and model comparison')


if __name__ == '__main__':
    main()
