#!/usr/bin/env python3
"""Replace exact unsubmitted local revisions after author and separate review."""
import argparse
import json
import sys
from pathlib import Path
from ddtp_agent_review_evidence import verified_finding
from ddtp_bind_followup_author_evidence import normalize_author
from ddtp_bind_offline_direct_selected import signed_sources, TOOLS
from ddtp_bind_separate_local_review import digest
from ddtp_import_agent_reviews import bound_separate_review
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

CORRECTIONS = (
    ('malin-independent-libaudit-common-shared-files-followup-001.json',
     'malin-independent-offline-assistant-current-selected-002.json',
     'DDTP-libaudit-common-shared-files-followup-001-manifest.json'),
    ('malin-independent-selected-003-libapt-pkg7.0-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-003.json',
     'DDTP-selected-003-libapt-pkg7.0-followup-v1-manifest.json'),
    ('malin-independent-selected-003-libjpeg62-turbo-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-003.json',
     'DDTP-selected-003-libjpeg62-turbo-followup-v1-manifest.json'),
    ('malin-independent-selected-004-libduktape207-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-004.json',
     'DDTP-selected-004-libduktape207-followup-v1-manifest.json'),
    ('malin-independent-selected-005-libc6-dev-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-005.json',
     'DDTP-selected-005-libc6-dev-followup-v1-manifest.json'),
    ('malin-independent-selected-006-libhunspell-1.7-0-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-006.json',
     'DDTP-selected-006-libhunspell-1.7-0-followup-v1-manifest.json'),
    ('malin-independent-selected-008-gnome-menus-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-008.json',
     'DDTP-selected-008-gnome-menus-followup-v1-manifest.json'),
    ('malin-independent-selected-008-qml6-module-qtquick-shapes-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-008.json',
     'DDTP-selected-008-qml6-module-qtquick-shapes-followup-v1-manifest.json'),
    ('malin-independent-selected-009-qt-git-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-009.json',
     'DDTP-selected-009-qt-git-followup-v1-manifest.json'),
    ('malin-independent-selected-010-bindings-windowing-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-010.json',
     'DDTP-selected-010-bindings-windowing-followup-v1-manifest.json'),
    ('malin-independent-selected-011-java-appimage-followup-v1.json',
     'malin-independent-offline-assistant-current-selected-011.json',
     'DDTP-selected-011-java-appimage-followup-v1-manifest.json'),
)


def verified(review_name, prior_name, manifest_name, signed):
    from ddtp_offline_live_lookup import signed_swedish
    for name in (review_name, prior_name, manifest_name):
        if Path(name).name != name:
            raise ValueError('Unrestricted evidence path')
    review, prior, manifest = (ROOT / n for n in (review_name, prior_name, manifest_name))
    r, p, m = (json.loads(f.read_text()) for f in (review, prior, manifest))
    for report in (r, p):
        batch, qa = report['batch'], report['qa_report']
        if (Path(batch).name != batch or Path(qa).name != qa
            or report.get('signed_source_verified') is not True
            or digest(ROOT / batch) != report['batch_sha256']
            or digest(ROOT / qa) != report['qa_sha256']):
            raise ValueError('Stale review evidence')
    batch = ROOT / r['batch']
    qa_path = ROOT / r['qa_report']
    qa = json.loads(qa_path.read_text())
    rows = json.loads(batch.read_text())
    entries = {}
    if 'rows' in m:
        entries = {entry['package']: entry for entry in m['rows']}
        if (len(entries) != len(m['rows']) or len(entries) != len(rows)
            or set(entries) != {row['package'] for row in rows}):
            raise ValueError('Manifest row mismatch')
        old_by_name = {r['package']: r for r in json.loads((ROOT / p['batch']).read_text())}
        for row in rows:
            entry = entries[row['package']]
            if (entry['source_sha256'] != row['source_sha256'] or entry['package'] not in old_by_name
                or candidate_sha(old_by_name[entry['package']]) != entry['original_candidate_sha256']
                or candidate_sha(row) != entry['revised_candidate_sha256']):
                raise ValueError('Manifest candidate mismatch')
    old_batch = ROOT / p['batch']
    if (m.get('source_batch') != old_batch.name or m.get('source_batch_sha256') != digest(old_batch)
        or m.get('revised_batch') != batch.name or m.get('revised_batch_sha256') != digest(batch)
        or qa.get('batch_sha256') != digest(batch) or set(qa.get('tools', [])) != TOOLS
        or qa.get('all_five_reports_current') != len(rows)):
        raise ValueError('Stale correction manifest or QA')
    authors = normalize_author(ROOT, review)
    old_rows = {x['package']: x for x in json.loads(old_batch.read_text())}
    checks = {x['package']: x for x in qa['rows']}
    result = []
    for row in rows:
        name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
        old = old_rows.get(name)
        check = checks.get(name, {})
        identity = entries.get(name, {}) if entries else m
        if (not old or name != identity.get('package') or source != identity.get('source_sha256')
            or sha(row['original_short'], row['original_long']) != source
            or old['source_sha256'] != source or old['description_md5'] != row['description_md5']
            or ('original_short' in m and old['candidate_short'] != m['original_short'])
            or ('revised_short' in m and row['candidate_short'] != m['revised_short'])
            or candidate_sha(old) == candidate
            or check.get('source_sha256') != source or check.get('candidate_sha256') != candidate
            or not check.get('all_five_reports_current') or check.get('lint_errors')
            or check.get('lint_warnings') or name not in authors
            or (name, row['description_md5'], row['original_short'], row['original_long']) not in signed):
            raise ValueError('Correction identity or QA mismatch: ' + name)
        previous = verified_finding(prior.name, digest(prior), old, source, candidate_sha(old), ROOT)
        finding = verified_finding(review.name, digest(review), row, source, candidate, ROOT)
        if not previous or previous['verdict'] != 'incorrect' or not finding or finding['verdict'] != 'equivalent':
            raise ValueError('Missing independent correction lineage: ' + name)
        if row['description_md5'] in signed_swedish():
            print('Held for signed-text reconciliation: ' + name, file=sys.stderr)
            continue
        if (requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short'] + ' ' + row['original_long'])
            or source_held(row) or revision_blocked(row, blocked_revisions())
            or structure_issues(row['original_long'], row['candidate_long']) or triage(row)['issues']):
            raise ValueError('Correction requires review: ' + name)
        validate(dict(row, language_checked=True))
        normalized, _ = authors[name]
        item = dict(row, language_checked=False, second_pass_checked=False, live_source_checked=False,
                    advisory_only=True, local_comparison_report=normalized.name,
                    local_comparison_sha256=digest(normalized),
                    separate_local_review_report=review.name, separate_local_review_sha256=digest(review),
                    separate_local_review_note=finding['note'])
        from ddtp_import_compared_drafts import local_evidence
        if not local_evidence(item, source, candidate) or not bound_separate_review(item, source, candidate):
            raise ValueError('Correction evidence cannot be bound: ' + name)
        result.append((old, item))
    return result


def apply(db, pairs, release, write=False):
    actions = []
    db.execute('BEGIN IMMEDIATE')
    try:
        for old, item in pairs:
            name, source, new = item['package'], item['source_sha256'], candidate_sha(item)
            if source_held(item) or revision_blocked(item, blocked_revisions()):
                actions.append((name, 'blocked_new_hold'))
                continue
            previous = candidate_sha(old)
            records = db.execute("SELECT candidate,item,evidence,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                                 (name, source)).fetchall()
            if len(records) == 1 and records[0][0] == new:
                actions.append((name, 'preserved'))
                continue
            if len(records) != 1 or records[0][0] != previous or records[0][3] != 'assistant_compared':
                actions.append((name, 'blocked_competing_or_changed'))
                continue
            _, raw, evidence, status = records[0]
            current, ev = json.loads(raw), json.loads(evidence or '{}')
            # Older local comparisons store this flag in the nested comparison.
            # Require an explicit false there when the top-level flag is absent.
            independent = ev.get('independent_account_review',
                ev.get('separate_local_comparison', {}).get('independent_account_review'))
            if (candidate_sha(current) != previous or current.get('live_source_checked')
                or current.get('original_short') != item['original_short']
                or current.get('original_long') != item['original_long']
                or ev.get('candidate_sha256') != previous or ev.get('source_sha256') != source
                or ev.get('status') != 'local_assistant_compared'
                or independent is not False):
                actions.append((name, 'blocked_unverified_predecessor'))
                continue
            if write:
                changed = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status=? AND item IS ? AND evidence IS ?",
                                     (name, source, previous, status, raw, evidence)).rowcount
                if changed != 1:
                    raise RuntimeError('Predecessor changed: ' + name)
                db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,retry) VALUES(?,?,?,?,?,?,'qa_pending',0)",
                           (name, source, new, item['popcon_rank'], release, json.dumps(item, ensure_ascii=False)))
            actions.append((name, 'replaced' if write else 'would_replace'))
        if write:
            db.commit()
        else:
            db.rollback()
    except Exception:
        db.rollback()
        raise
    return actions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    from ddtp_build_debian_fallback import INDEX
    signed = signed_sources()
    pairs = [pair for config in CORRECTIONS for pair in verified(*config, signed)]
    db = connect()
    try:
        print(json.dumps(apply(db, pairs, digest(INDEX/'InRelease'), args.apply), indent=2))
    finally:
        db.close()


if __name__ == '__main__':
    main()
