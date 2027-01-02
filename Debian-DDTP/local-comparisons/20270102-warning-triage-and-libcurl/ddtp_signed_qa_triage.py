#!/usr/bin/env python3
"""Index signed DDTP QA errors for source review. Never submit translations."""
import hashlib
import json
import csv
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha

ROOT = Path(__file__).resolve().parent

SEMANTIC_WARNINGS = frozenset({
    'typo', 'duplicate-words', 'repeated-words', 'forbidden-term', 'terminology',
    'large-number-grouping', 'numeric-mismatch', 'metavariable-translation',
    'source-equals-translation', 'date-format',
})


def warning_reviews(root, release, revision):
    """Load local assessments; exact batch and QA hashes are checked on use."""
    reviews = {}
    for path in sorted(root.glob('DDTP-signed-warning-review-*.json')):
        try:
            data = json.loads(path.read_text())
            if (data.get('release_sha256') != release or data.get('linter_revision') != revision
                    or data.get('scope') != 'local semantic review of signed source and candidate; no DDTSS action'):
                continue
            for row in data['rows']:
                if row.get('verdict') == 'equivalent' and row.get('note'):
                    key = tuple(row.get(k) for k in ('package', 'source_sha256', 'candidate_sha256',
                        'batch', 'batch_sha256', 'report', 'qa_sha256'))
                    reviews[key] = dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                                        note=row['note'])
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return reviews


def collect_warnings(folder, ranks, linter_revision, review_root=ROOT):
    """Rank hash-bound semantic warnings for review without treating them as errors."""
    from ddtp_content_scope import requires_scope_review
    from ddtp_local_translate import RISK
    findings = []
    reviews = warning_reviews(review_root, folder.name, linter_revision)
    for report in sorted(folder.glob('DDTP-signed-qa-inventory-*-alla-granskningar.json')):
        try:
            data = json.loads(report.read_text())
            batch = report.with_name(report.name.replace('-alla-granskningar.json', '.json'))
            raw = batch.read_bytes()
            if (data.get('batch_sha256') != hashlib.sha256(raw).hexdigest()
                    or data.get('linter_revision') != linter_revision):
                continue
            rows = {r['package']: r for r in json.loads(raw)}
            batch_hash = hashlib.sha256(raw).hexdigest()
            qa_hash = hashlib.sha256(report.read_bytes()).hexdigest()
            for q in data['rows']:
                warnings = [dict(rule=w['rule'], field=w.get('field'))
                            for w in q.get('lint_warnings', [])
                            if w.get('rule') in SEMANTIC_WARNINGS]
                r = rows.get(q['package'])
                if (not warnings or not r or sha(r['original_short'], r['original_long']) != q.get('source_sha256')
                        or candidate_sha(r) != q.get('candidate_sha256')
                        or requires_scope_review(r['original_short'], r['original_long'])
                        or RISK.search(r['original_short'] + ' ' + r['original_long'])):
                    continue
                finding = dict(package=q['package'], description_md5=r.get('description_md5'),
                    source_sha256=q['source_sha256'], candidate_sha256=q['candidate_sha256'],
                    popcon_rank=ranks.get(q['package']), batch=batch.name, report=report.name,
                    warnings=warnings, status='advisory_review_needed')
                proof = reviews.get((q['package'], q['source_sha256'], q['candidate_sha256'],
                                     batch.name, batch_hash, report.name, qa_hash))
                if proof:
                    finding.update(status='flagged_fields_reviewed_locally', local_review=proof)
                findings.append(finding)
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return sorted(findings, key=lambda r: (r['popcon_rank'] or 2147483647, r['package']))


def collect(folder):
    findings = {}
    for report in sorted(folder.glob('DDTP-signed-qa-inventory-*-alla-granskningar.json')):
        try:
            data = json.loads(report.read_text())
            batch = report.with_name(report.name.replace('-alla-granskningar.json', '.json'))
            raw = batch.read_bytes()
            if hashlib.sha256(raw).hexdigest() != data['batch_sha256']:
                continue
            rows = {r['package']: r for r in json.loads(raw)}
            for q in data['rows']:
                if not q.get('lint_errors'):
                    continue
                r = rows.get(q['package'])
                if (not r or sha(r['original_short'], r['original_long']) != q['source_sha256']
                        or candidate_sha(r) != q['candidate_sha256']):
                    continue
                key = (q['package'], q['source_sha256'], q['candidate_sha256'])
                findings[key] = dict(package=key[0], source_sha256=key[1], candidate_sha256=key[2],
                    description_md5=r.get('description_md5'), batch=batch.name, report=report.name,
                    errors=q['lint_errors'], release_sha256=folder.name, status='requires_source_review')
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return list(findings.values())



def annotate_pending_reconciliations(findings, root):
    """Recognize hash-bound read-only live comparisons without claiming publication."""
    for receipt_path in root.glob('DDTP-signed-pending-reconciliation-*.json'):
        try:
            receipt=json.loads(receipt_path.read_text())
            name=receipt['snapshot']
            if (Path(name).name != name or receipt.get('state') != 'pending_source_equivalent'
                or receipt.get('read_only') is not True or receipt.get('owner') != 'yeager'
                or not receipt.get('assessment') or not receipt.get('checked_at')):
                continue
            snapshot=root/name
            raw=snapshot.read_bytes()
            digest=hashlib.sha256(raw).hexdigest()
            report=json.loads(snapshot.with_name(snapshot.stem+'-alla-granskningar.json').read_text())
            if digest != receipt['snapshot_sha256'] or report['batch_sha256'] != digest:
                continue
            row=next(r for r in json.loads(raw) if r['package']==receipt['package'])
            qa=next(r for r in report['rows'] if r['package']==receipt['package'])
            candidate=candidate_sha(row)
            if (not qa.get('all_five_reports_current') or qa.get('lint_errors')
                or sha(row['original_short'],row['original_long']) != receipt['source_sha256']
                or row['source_sha256'] != receipt['source_sha256']
                or qa['source_sha256'] != receipt['source_sha256']
                or qa['candidate_sha256'] != candidate
                or candidate != receipt['live_candidate_sha256']
                or row.get('signed_previous_sha256') != receipt['previous_sha256']):
                continue
            for finding in findings:
                if (finding['status']=='requires_source_review'
                    and finding['package']==receipt['package']
                    and finding['source_sha256']==receipt['source_sha256']
                    and finding['candidate_sha256']==receipt['previous_sha256']
                    and finding['release_sha256']==row['release_sha256']):
                    finding.update(status='pending_source_equivalent',
                        live_candidate_sha256=candidate,assessment=receipt['assessment'])
        except (OSError,ValueError,KeyError,TypeError,StopIteration):
            continue


def annotate_saved_corrections(findings, root):
    """Distinguish a signed error from an already saved live correction."""
    from ddtp_current_submitted_revisions import import_signed_live_corrections
    records, rows = {}, {}
    import_signed_live_corrections(root, records, rows)
    paragraph_receipts = {}
    for log in root.glob('DDTP-signed-paragraph-corrections-*.jsonl'):
        try:
            batch = log.with_suffix('.json')
            raw = batch.read_bytes()
            report = json.loads(batch.with_name(batch.stem + '-alla-granskningar.json').read_text())
            if report['batch_sha256'] != hashlib.sha256(raw).hexdigest():
                continue
            checks = {r['package']: r for r in report['rows']}
            proposals = {r['package']: r for r in json.loads(raw)}
            for line in log.read_text().splitlines():
                receipt = json.loads(line)
                name = receipt.get('package')
                row, check = proposals.get(name), checks.get(name)
                if (not row or not check or receipt.get('status') != 'saved_verified'
                    or not receipt.get('description_id')
                    or not check.get('all_five_reports_current') or check.get('lint_errors')
                    or sha(row['original_short'], row['original_long']) != row['source_sha256']
                    or check.get('source_sha256') != row['source_sha256']
                    or check.get('candidate_sha256') != candidate_sha(row)
                    or receipt.get('source_sha256') != row['source_sha256']
                    or receipt.get('candidate_sha256') != candidate_sha(row)):
                    continue
                paragraph_receipts[(name, row['source_sha256'], row.get('previous_sha256'))] = (
                    candidate_sha(row), receipt['description_id'])
        except (OSError, ValueError, KeyError, TypeError):
            continue
    for finding in findings:
        row = rows.get(finding['package'])
        if (row and row.get('signed_previous_sha256') == finding['candidate_sha256']
                and row.get('release_sha256') == finding.get('release_sha256')):
            finding['status'] = ('live_source_equivalent'
                if records[finding['package']].get('verification')=='existing_owner_live_readback'
                else 'live_correction_saved')
            finding['live_candidate_sha256'] = candidate_sha(row)
            finding['description_id'] = row['description_id']
        saved = paragraph_receipts.get((finding['package'], finding['source_sha256'],
                                        finding['candidate_sha256']))
        if saved:
            finding.update(status='live_correction_saved', live_candidate_sha256=saved[0],
                           description_id=saved[1])
    # A separately assessed public revision may already resolve a signed finding.
    # Bind the assessment to the precise signed source and candidate.
    for path in root.glob('DDTP-signed-qa-fixes-*-live-check.json'):
        try:
            for check in json.loads(path.read_text()):
                if (check.get('state') != 'public_source_equivalent'
                    or not check.get('description_id') or not check.get('assessment')):
                    continue
                for finding in findings:
                    if (finding['status'] == 'requires_source_review'
                        and finding['package'] == check.get('package')
                        and finding['source_sha256'] == check.get('source_sha256')
                        and finding['candidate_sha256'] == check.get('previous_sha256')):
                        finding.update(status='public_source_equivalent',
                                       description_id=check['description_id'],
                                       assessment=check['assessment'])
        except (OSError, ValueError, TypeError):
            continue
    # A newer pending revision may already resolve an older signed finding.
    # This evidence never establishes publication or an independent approval.
    for path in root.glob('DDTP-signed-qa-live-readback-*-receipt.json'):
        try:
            check = json.loads(path.read_text())
            snapshot = path.with_name(path.name.replace('-receipt.json', '.json'))
            raw = snapshot.read_bytes()
            report = json.loads(snapshot.with_name(snapshot.stem+'-alla-granskningar.json').read_text())
            row = json.loads(raw)[0]
            pending = check.get('state') == 'pending_source_equivalent'
            if pending:
                from ddtp_queue_review_corrected import canon
                read_raw = (root/'DDTP-signed-qa-pending-read-026.json').read_bytes()
                read = next(r for r in json.loads(read_raw) if r['package'] == row['package'])
                if (hashlib.sha256(read_raw).hexdigest() != check.get('pending_read_sha256')
                    or read.get('state') != 'proposed_pending' or not read.get('source_matches')
                    or read.get('source_sha256') != row.get('source_sha256')
                    or read.get('proposed_sha256') != candidate_sha(row)
                    or canon(read['live_short']) != canon(row['candidate_short'])
                    or canon(read['live_long']) != canon(row['candidate_long'])):
                    continue
            if (check.get('state') not in ('live_source_equivalent', 'pending_source_equivalent') or not check.get('assessment')
                or hashlib.sha256(raw).hexdigest() != check['snapshot_sha256']
                or report['batch_sha256'] != check['snapshot_sha256']
                or not report['rows'][0]['all_five_reports_current'] or report['rows'][0]['lint_errors']
                or report['rows'][0]['package'] != row['package']
                or report['rows'][0]['source_sha256'] != row['source_sha256']
                or report['rows'][0]['candidate_sha256'] != candidate_sha(row)
                or candidate_sha(row) != check['live_candidate_sha256']
                or sha(row['original_short'], row['original_long']) != row['source_sha256']):
                continue
            for finding in findings:
                if (finding['status'] == 'requires_source_review'
                    and finding['package'] == check['package']
                    and finding['source_sha256'] == check['source_sha256']
                    and finding['candidate_sha256'] == check['previous_sha256']):
                    finding.update(status=('pending_source_equivalent' if pending else 'live_source_equivalent'),
                        description_id=check.get('description_id'),
                        live_candidate_sha256=check['live_candidate_sha256'], assessment=check['assessment'])
        except (OSError, ValueError, KeyError, TypeError, IndexError, StopIteration):
            continue
    annotate_pending_reconciliations(findings, root)
    annotate_pending_source_comparisons(findings, root)
    annotate_held_proposals(findings, root)
    return findings


def annotate_held_proposals(findings, root):
    """Keep source-unavailable proposals visible without implying submission."""
    for path in root.glob('DDTP-imagick-preflight-*.json'):
        try:
            p=json.loads(path.read_text())
            batch=root/'DDTP-signed-qa-fixes-015.json'
            raw=batch.read_bytes()
            qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
            if (p.get('state')!='source_unavailable' or not p.get('read_only')
                or p.get('batch_sha256')!=hashlib.sha256(raw).hexdigest()
                or qa.get('batch_sha256')!=p['batch_sha256']):
                continue
            row=next(r for r in json.loads(raw) if r['package']==p['package'])
            q=next(r for r in qa['rows'] if r['package']==p['package'])
            if (not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256')!=p['source_sha256']
                or q.get('candidate_sha256')!=p['proposed_sha256']
                or candidate_sha(row)!=p['proposed_sha256']
                or row.get('signed_previous_sha256')!=p['previous_sha256']):
                continue
            for f in findings:
                if (f['status']=='requires_source_review' and f['package']==p['package']
                    and f['source_sha256']==p['source_sha256']
                    and f['candidate_sha256']==p['previous_sha256']):
                    f.update(status='source_compared_submission_held',
                             proposed_sha256=p['proposed_sha256'],checked_at=p['checked_at'])
        except (OSError,ValueError,KeyError,TypeError,StopIteration):
            continue
    final=root/'DDTP-final-signed-preflight-106.json'
    if not final.exists():
        return
    for p in json.loads(final.read_text()):
        if p.get('state')!='source_unavailable' or not p.get('read_only'):
            continue
        for number in ('015','017'):
            batch=root/('DDTP-signed-qa-fixes-'+number+'.json')
            raw=batch.read_bytes()
            if hashlib.sha256(raw).hexdigest()!=p.get('batch_sha256'):
                continue
            qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
            if qa.get('batch_sha256')!=p['batch_sha256']:
                continue
            row=next((r for r in json.loads(raw) if r['package']==p['package']),{})
            q=next((r for r in qa['rows'] if r['package']==p['package']),{})
            if (not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256')!=p['source_sha256']
                or q.get('candidate_sha256')!=p['proposed_sha256']
                or not row or candidate_sha(row)!=p['proposed_sha256']
                or row.get('signed_previous_sha256')!=p['previous_sha256']):
                continue
            for f in findings:
                if (f['status']=='requires_source_review' and f['package']==p['package']
                    and f['source_sha256']==p['source_sha256']
                    and f['candidate_sha256']==p['previous_sha256']):
                    f.update(status='source_compared_submission_held',
                             proposed_sha256=p['proposed_sha256'],checked_at=p['checked_at'])


def annotate_pending_source_comparisons(findings, root):
    """Recognize source-equivalent pending text without claiming publication."""
    from ddtp_current_submitted_revisions import current_submitted_index
    from ddtp_queue_review_corrected import canon
    batch=root/'DDTP-pending-source-comparison-101.json'
    report=batch.with_name(batch.stem+'-alla-granskningar.json')
    audit=root/'DDTP-signed-pending-audit-100.json'
    if not all(p.exists() for p in (batch,report,audit)):
        return
    raw=batch.read_bytes()
    qa=json.loads(report.read_text())
    if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
        return
    checks={r['package']:r for r in qa['rows']}
    observed={r['package']:r for r in json.loads(audit.read_text())}
    records,live=current_submitted_index(root)
    by_name={f['package']:f for f in findings}
    for row in json.loads(raw):
        name=row['package']; f=by_name.get(name); q=checks.get(name,{}); a=observed.get(name,{})
        current=live.get(name); receipt=records.get(name,{})
        if (not f or f['status']!='requires_source_review' or not current
            or a.get('owner')!='yeager' or not a.get('source_matches')
            or a.get('live_candidate_sha256')!=candidate_sha(row)
            or not q.get('all_five_reports_current') or q.get('lint_errors')
            or q.get('source_sha256')!=row.get('source_sha256')
            or q.get('candidate_sha256')!=candidate_sha(row)
            or row.get('source_sha256')!=f.get('source_sha256')
            or row.get('signed_previous_sha256')!=f.get('candidate_sha256')
            or canon(current['original_short'])!=canon(row['original_short'])
            or canon(current['original_long'])!=canon(row['original_long'])
            or canon(current['candidate_short'])!=canon(row['candidate_short'])
            or canon(current['candidate_long'])!=canon(row['candidate_long'])
            or not receipt.get('description_id')):
            continue
        f.update(status='live_source_equivalent',description_id=receipt['description_id'],
                 live_candidate_sha256=candidate_sha(row),
                 assessment='Pending owner text compared with signed English; publication unverified.')


def annotate_reviewed_unavailable(findings, root):
    """Keep verified local corrections distinct from unavailable live descriptions."""
    from ddtp_submit_signed_corrections import signed_previous
    journal = root / 'DDTP-signed-correction-queue.jsonl'
    if not journal.exists():
        return
    latest = {}
    for line in journal.read_text().splitlines():
        if line.strip():
            event = json.loads(line)
            latest[(event.get('package'), event.get('batch'))] = event
    for finding in findings:
        if finding['status'] != 'requires_source_review':
            continue
        for batch in sorted(root.glob('DDTP-signed-qa-fixes-???.json'), reverse=True):
            if batch.name not in {f'DDTP-signed-qa-fixes-{n}.json' for n in range(560, 565)}:
                continue
            event = latest.get((finding['package'], batch.name), {})
            if event.get('status') != 'source_unavailable':
                continue
            try:
                row = next(r for r in json.loads(batch.read_text())
                           if r['package'] == finding['package']
                           and r.get('source_sha256') == finding['source_sha256']
                           and r.get('signed_previous_sha256') == finding['candidate_sha256']
                           and r.get('release_sha256') == finding['release_sha256'])
                if not signed_previous(row, batch):
                    continue
            except (OSError, ValueError, KeyError, TypeError, StopIteration):
                continue
            finding.update(status='source_compared_submission_held',
                           proposed_sha256=candidate_sha(row), batch_correction=batch.name,
                           submission_status='source_unavailable',
                           assessment='Exact signed predecessor and separate local review verified; live description unavailable.')
            break


def main():
    status = json.loads((ROOT / 'DDTP-signed-qa-status.json').read_text())
    release = status['release_sha256']
    if len(release) != 64 or any(c not in '0123456789abcdef' for c in release):
        raise ValueError('Invalid release hash')
    folder = ROOT / '.ddtp-signed-qa' / release
    if not folder.is_dir():
        raise FileNotFoundError(folder)
    findings = annotate_saved_corrections(collect(folder), ROOT)
    annotate_reviewed_unavailable(findings, ROOT)
    write_json(ROOT / 'DDTP-signed-qa-triage.json',
               dict(release_sha256=release, advisory_only=True, findings=findings))
    with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
        ranks = {r['paket']: int(r['popcon_rank']) for r in csv.DictReader(stream, delimiter='\t')}
    import subprocess
    from linta_ddtp_batch import LINTER
    revision = subprocess.check_output(['git', '-C', str(LINTER.parent), 'rev-parse', 'HEAD'],
                                       text=True).strip()
    warnings = collect_warnings(folder, ranks, revision)
    write_json(ROOT / 'DDTP-signed-qa-warning-queue.json',
               dict(release_sha256=release, linter_revision=revision, advisory_only=True,
                    findings=warnings))
    print('Signed QA source-review findings:', len(findings))


if __name__ == '__main__':
    main()
