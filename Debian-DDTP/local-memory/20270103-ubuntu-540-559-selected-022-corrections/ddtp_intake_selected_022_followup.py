#!/usr/bin/env python3
"""Strict local intake for selected-022 followups. Dry-run unless --apply is given."""
import argparse
import json
import sqlite3
from pathlib import Path

from ddtp_bind_followup_author_evidence import normalize_author
from ddtp_bind_offline_direct_selected import signed_sources, TOOLS
from ddtp_agent_review_evidence import verified_finding, digest
from ddtp_import_compared_drafts import local_evidence
from ddtp_import_agent_reviews import bound_separate_review
from ddtp_offline_review import ROOT, SPOOL
from ddtp_build_debian_fallback import INDEX, verify_indexes
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

PRIOR = 'malin-independent-offline-assistant-current-selected-022.json'
REVIEW = 'malin-independent-selected-022-held-corrected-001.json'
MANIFEST = 'DDTP-selected-022-held-corrected-001-manifest.json'
VERDICTS = {'rpm-common': 'incorrect', 'libsemanage-common': 'incorrect', 'stunnel4': 'equivalent'}


def indexed(rows):
    result = {r['package']: r for r in rows}
    if len(result) != len(rows):
        raise ValueError('Duplicate package evidence')
    return result


def verified(signed):
    prior_path, review_path, manifest_path = (ROOT / p for p in (PRIOR, REVIEW, MANIFEST))
    prior, review, manifest = (json.loads(p.read_text()) for p in (prior_path, review_path, manifest_path))
    for report in (prior, review):
        if (report.get('reviewer') != 'separate-agent-malin-role'
            or report.get('signed_source_verified') is not True
            or report.get('scope') not in ('local only; no DDTSS action', 'local only',
                'local only; no DDTSS account votes or publication asserted')
            or any(not report.get(k) or Path(report[k]).name != report[k]
                   for k in ('batch', 'qa_report'))
            or digest(ROOT / report['batch']) != report.get('batch_sha256')
            or digest(ROOT / report['qa_report']) != report.get('qa_sha256')):
            raise ValueError('Stale independent review')
    old_batch, batch, qa_path = ROOT / prior['batch'], ROOT / review['batch'], ROOT / review['qa_report']
    qa = json.loads(qa_path.read_text())
    if (manifest.get('source_batch') != old_batch.name
        or manifest.get('source_batch_sha256') != digest(old_batch)
        or manifest.get('revised_batch') != batch.name
        or manifest.get('revised_batch_sha256') != digest(batch)
        or manifest.get('signed_source_verified') is not True
        or qa.get('batch_sha256') != digest(batch) or set(qa.get('tools', [])) != TOOLS
        or qa.get('total') != len(VERDICTS) or qa.get('all_five_reports_current') != len(VERDICTS)
        or qa.get('lint_errors') or qa.get('lint_warnings') or qa.get('surface_validation_errors')):
        raise ValueError('Stale correction lineage or QA')
    old = indexed(json.loads(old_batch.read_text()))
    rows = indexed(json.loads(batch.read_text()))
    stunnel_review = ROOT / 'malin-independent-selected-022-stunnel4-corrected-001.json'
    if (manifest.get('stunnel_prior_review') != stunnel_review.name
        or manifest.get('stunnel_prior_review_sha256') != digest(stunnel_review)
        or not (stunnel_finding := verified_finding(
            stunnel_review.name, digest(stunnel_review), rows['stunnel4'],
            rows['stunnel4']['source_sha256'], candidate_sha(rows['stunnel4'])))
        or stunnel_finding.get('verdict') != 'equivalent'):
        raise ValueError('Stale prior stunnel review')
    before, after, checks, lineage = (indexed(x) for x in
        (prior['rows'], review['rows'], qa['rows'], manifest['rows']))
    if any(set(group) != set(VERDICTS) for group in (rows, after, checks, lineage)):
        raise ValueError('Unexpected correction set')
    from ddtp_offline_live_lookup import signed_swedish
    published = signed_swedish()
    authors = normalize_author(ROOT, review_path)
    result = []
    for name, row in rows.items():
        previous = old[name]
        source, candidate = row['source_sha256'], candidate_sha(row)
        previous_hash = candidate_sha(previous)
        check, link = checks[name], lineage[name]
        prior_finding = verified_finding(PRIOR, digest(prior_path), previous, source, previous_hash)
        finding = verified_finding(REVIEW, digest(review_path), row, source, candidate)
        if (sha(row['original_short'], row['original_long']) != source
            or previous['source_sha256'] != source or previous['description_md5'] != row['description_md5']
            or (name, row['description_md5'], row['original_short'], row['original_long']) not in signed
            or previous_hash == candidate or link.get('source_sha256') != source
            or link.get('original_candidate_sha256') != previous_hash
            or link.get('revised_candidate_sha256') != candidate
            or check.get('source_sha256') != source or check.get('candidate_sha256') != candidate
            or not check.get('all_five_reports_current')
            or not all(check.get('tools_current', {}).get(t) for t in TOOLS)
            or check.get('lint_errors') or check.get('lint_warnings') or check.get('surface_validation_error')
            or not prior_finding or prior_finding['verdict'] != VERDICTS[name]
            or not finding or finding['verdict'] != 'equivalent' or name not in authors):
            raise ValueError('Correction evidence mismatch: ' + name)
        if row['description_md5'] in published:
            raise ValueError('Signed Swedish already present; reconcile: ' + name)
        if (requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short'] + ' ' + row['original_long'])
            or source_held(row) or revision_blocked(row, blocked_revisions())
            or structure_issues(row['original_long'], row['candidate_long']) or triage(row)['issues']):
            raise ValueError('Correction requires review: ' + name)
        validate(dict(row, language_checked=True))
        normalized, _ = authors[name]
        item = dict(row, language_checked=False, second_pass_checked=False, live_source_checked=False,
                    advisory_only=True, local_comparison_report=normalized.name,
                    local_comparison_sha256=digest(normalized), separate_local_review_report=REVIEW,
                    separate_local_review_sha256=digest(review_path), separate_local_review_note=finding['note'])
        if not local_evidence(item, source, candidate) or not bound_separate_review(item, source, candidate):
            raise ValueError('Unusable promotion evidence: ' + name)
        result.append((previous, item))
    return result


def plan(db, pairs):
    actions = []
    for old, item in pairs:
        name, source, candidate = item['package'], item['source_sha256'], candidate_sha(item)
        previous = candidate_sha(old)
        records = db.execute("""SELECT candidate,item,evidence,status FROM jobs
            WHERE package=? AND source=? AND status<>'superseded'""", (name, source)).fetchall()
        action = 'blocked_competing_or_changed'
        if len(records) == 1 and records[0][0] == candidate:
            action = 'already_present'
        elif len(records) == 1 and records[0][0] == previous and records[0][3] == 'assistant_compared':
            _, raw, evidence, _ = records[0]
            current, ev = json.loads(raw), json.loads(evidence or '{}')
            independent = ev.get('independent_account_review',
                (ev.get('separate_local_comparison') or {}).get('independent_account_review'))
            if (candidate_sha(current) == previous and not current.get('live_source_checked')
                and current['original_short'] == item['original_short']
                and current['original_long'] == item['original_long']
                and ev.get('candidate_sha256') == previous and ev.get('source_sha256') == source
                and ev.get('status') == 'local_assistant_compared' and independent is False):
                action = 'would_replace'
            else:
                action = 'blocked_unverified_predecessor'
        actions.append(dict(package=name, source_sha256=source, previous_candidate_sha256=previous,
                            candidate_sha256=candidate, action=action))
    return actions


def apply(db, signed, release):
    """Revalidate proofs and compare-and-swap local jobs in one transaction."""
    db.execute('BEGIN IMMEDIATE')
    try:
        verify_indexes()
        if digest(INDEX / 'InRelease') != release:
            raise ValueError('Signed release changed')
        pairs = verified(signed)
        actions = plan(db, pairs)
        for (old, item), action in zip(pairs, actions, strict=True):
            if action['action'] != 'would_replace':
                continue
            name, source, candidate = item['package'], item['source_sha256'], candidate_sha(item)
            previous = candidate_sha(old)
            records = db.execute("""SELECT candidate,item,evidence,status FROM jobs
                WHERE package=? AND source=? AND status<>'superseded'""", (name, source)).fetchall()
            if len(records) != 1 or records[0][0] != previous or records[0][3] != 'assistant_compared':
                raise ValueError('Active predecessor changed: ' + name)
            _, raw, evidence, status = records[0]
            current, ev = json.loads(raw), json.loads(evidence or '{}')
            independent = ev.get('independent_account_review',
                (ev.get('separate_local_comparison') or {}).get('independent_account_review'))
            if (candidate_sha(current) != previous or current.get('live_source_checked')
                or current.get('original_short') != item['original_short']
                or current.get('original_long') != item['original_long']
                or ev.get('candidate_sha256') != previous or ev.get('source_sha256') != source
                or ev.get('status') != 'local_assistant_compared' or independent is not False):
                raise ValueError('Predecessor evidence changed: ' + name)
            changed = db.execute("""UPDATE jobs SET status='superseded'
                WHERE package=? AND source=? AND candidate=? AND status=?
                AND item IS ? AND evidence IS ?""",
                (name, source, previous, status, raw, evidence)).rowcount
            if changed != 1:
                raise ValueError('CAS changed: ' + name)
            db.execute("""INSERT INTO jobs(package,source,candidate,rank,release,item,status,retry)
                VALUES(?,?,?,?,?,?,'qa_pending',0)""",
                (name, source, candidate, item['popcon_rank'], release, json.dumps(item, ensure_ascii=False)))
            action['action'] = 'replaced'
        db.commit()
        return actions
    except Exception:
        db.rollback()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Apply verified corrections to the local queue')
    args = parser.parse_args()
    verify_indexes()
    release = digest(INDEX / 'InRelease')
    signed = signed_sources()
    if args.apply:
        from ddtp_offline_review import connect
        db = connect()
    else:
        db = sqlite3.connect((SPOOL / 'queue.sqlite3').as_uri() + '?mode=ro', uri=True)
    try:
        actions = apply(db, signed, release) if args.apply else plan(db, verified(signed))
        print(json.dumps(actions, indent=2))
    finally:
        db.close()


if __name__ == '__main__':
    main()
