#!/usr/bin/env python3
"""Bind exact direct Malin findings to local assistant_compared revisions only.

Historical five-tool QA is kept as evidence. A changed candidate is reported
as blocked. This is an attachment-only proof in jobs.item: downstream
comparison_metadata still evaluates the untouched jobs.evidence model pass;
no extra local pass, account review or DDTSS action is inferred.
"""
import argparse
import json
import re
import sqlite3
from pathlib import Path

from ddtp_bind_separate_local_review import digest
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_workbench_semantic_stage import blocked_revisions, revision_blocked, source_held

REPORTS = (
    ROOT / 'malin-independent-offline-direct-165-selected.json',
    ROOT / 'malin-independent-offline-direct-166-selected.json',
) + tuple(sorted(p for p in ROOT.glob('malin-independent-offline-assistant-current-selected-*.json')
                 if re.fullmatch(r'malin-independent-offline-assistant-current-selected-\d{3}\.json', p.name)))
TOOLS = {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}
BATCH_NAME = re.compile(r'\.ddtp-offline-review/batch-[0-9a-f]{20}\.json\Z')
CURRENT_BATCHES = {p.name: p.name.replace('malin-independent-offline-', 'DDTP-offline-', 1)
                   for p in REPORTS[2:]}


def scoped_punctuation(row, check, report_path):
    """Accept the reviewed source typo only for its immutable 021 evidence."""
    path = ROOT / 'DDTP-selected-021-android-punctuation-triage-001.json'
    if report_path.name != 'malin-independent-offline-assistant-current-selected-021.json':
        return False
    try:
        triage = json.loads(path.read_text())
        finding, = triage['rows']
        warnings = check.get('lint_warnings') or []
        return (triage['batch_sha256'] == digest(ROOT / triage['batch'])
                and triage['qa_sha256'] == digest(ROOT / triage['qa_report'])
                and triage['independent_review_report'] == report_path.name
                and triage['independent_review_sha256'] == digest(report_path)
                and finding['package'] == row['package'] == 'android-libbase'
                and finding['source_sha256'] == row['source_sha256']
                and finding['candidate_sha256'] == candidate_sha(row)
                and finding['verdict'] == 'benign_source_punctuation_typo'
                and len(warnings) == 1 and warnings[0]['rule'] == 'inconsistent-punctuation'
                and warnings[0]['field'] == 'paragraph-1'
                and 'etc..' in row['original_long']
                and 'med mera.\n' in row['candidate_long'])
    except (OSError, ValueError, KeyError, TypeError):
        return False


def scoped_022_warning(row, check, report_path):
    """Verify the exact source, revision and warning set in the 022 triage."""
    expected = {
        'libkdb5-10t64': ('benign_literal_repetition', {'duplicate-words'}),
        'libtimezonemap-data': ('benign_source_punctuation',
                                {'end-stop-mismatch', 'inconsistent-punctuation'}),
        'libc6-dbg': ('benign_separator_translation', {'punctuation-mismatch'}),
    }
    if report_path.name != 'malin-independent-offline-assistant-current-selected-022.json':
        return False
    try:
        triage = json.loads((ROOT / 'DDTP-selected-022-warning-triage-001.json').read_text())
        finding = next(r for r in triage['rows'] if r['package'] == row['package'])
        verdict, rules = expected[row['package']]
        warnings = check.get('lint_warnings') or []
        return (triage['batch'] == 'DDTP-offline-assistant-current-selected-022.json'
                and triage['qa_report'] == 'DDTP-offline-assistant-current-selected-022-alla-granskningar.json'
                and triage['batch_sha256'] == digest(ROOT / triage['batch'])
                and triage['qa_sha256'] == digest(ROOT / triage['qa_report'])
                and finding['source_sha256'] == row['source_sha256']
                and finding['candidate_sha256'] == candidate_sha(row)
                and finding['verdict'] == verdict and bool(finding['note'].strip())
                and set(finding['warning_rules']) == rules
                and len(warnings) == len(rules)
                and {w['rule'] for w in warnings} == rules)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return False


def scoped_023_warning(row, check, report_path):
    """Only the independently reviewed SPICE source fragment is exempt."""
    if (report_path.name != 'malin-independent-offline-assistant-current-selected-023.json'
            or row.get('package') != 'libspice-client-glib-2.0-8'):
        return False
    try:
        triage = json.loads((ROOT / 'DDTP-selected-023-warning-triage-001.json').read_text())
        finding = next(r for r in triage['rows'] if r['package'] == row['package'])
        warnings = check.get('lint_warnings') or []
        return (triage['batch'] == 'DDTP-offline-assistant-current-selected-023.json'
                and triage['qa_report'] == 'DDTP-offline-assistant-current-selected-023-alla-granskningar.json'
                and triage['batch_sha256'] == digest(ROOT / triage['batch'])
                and triage['qa_sha256'] == digest(ROOT / triage['qa_report'])
                and finding['source_sha256'] == row['source_sha256']
                and finding['candidate_sha256'] == candidate_sha(row)
                and finding['verdict'] == 'benign_source_punctuation'
                and set(finding['warning_rules']) == {'end-stop-mismatch', 'inconsistent-punctuation'}
                and len(warnings) == 2 and {w['rule'] for w in warnings} == set(finding['warning_rules'])
                and all(w['field'] == 'paragraph-1' for w in warnings))
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return False


def signed_sources():
    verify_indexes()
    signed = set()
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(INDEX / filename):
            if lines and lines[0].startswith('Description-en: '):
                short = lines[0].split(': ', 1)[1]
                long = '\n'.join(lines[1:])
                signed.add((package, md5, short, long))
    return signed


def selected(report_path, signed):
    proof = json.loads(report_path.read_text())
    batch_name = proof.get('batch', '')
    if not (BATCH_NAME.fullmatch(batch_name) or
            CURRENT_BATCHES.get(report_path.name) == batch_name):
        raise ValueError('Unrestricted batch path')
    qa_name = batch_name[:-5] + '-alla-granskningar.json'
    if proof.get('qa_report') != qa_name:
        raise ValueError('Unrestricted QA path')
    batch, qa_path = ROOT / batch_name, ROOT / qa_name
    rows = json.loads(batch.read_text())
    qa = json.loads(qa_path.read_text())
    if (proof.get('reviewer') != 'separate-agent-malin-role'
        or proof.get('signed_source_verified') is not True
        or proof.get('batch_sha256') != digest(batch)
        or proof.get('qa_sha256') != digest(qa_path)
        or qa.get('batch_sha256') != digest(batch)
        or qa.get('total') != len(rows)
        or qa.get('all_five_reports_current') != len(rows)
        or set(qa.get('tools', [])) != TOOLS):
        raise ValueError('Stale or incomplete direct review/QA')
    batch_by = {r['package']: r for r in rows}
    qa_by = {r['package']: r for r in qa['rows']}
    findings = {f['package']: f for f in proof['rows']}
    if (len(batch_by) != len(rows) or len(qa_by) != len(rows)
        or len(findings) != len(proof['rows'])):
        raise ValueError('Duplicate package in proof')
    verified = []
    for name, finding in findings.items():
        row, check = batch_by.get(name), qa_by.get(name)
        if row is None or check is None:
            raise ValueError('Unmatched selected row: ' + name)
        source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
        if (row.get('source_sha256') != source
            or finding.get('source_sha256') != source
            or finding.get('candidate_sha256') != candidate
            or finding.get('verdict') not in ('equivalent', 'incorrect', 'uncertain') or not finding.get('note')
            or check.get('source_sha256') != source
            or check.get('candidate_sha256') != candidate
            or check.get('all_five_reports_current') is not True
            or check.get('lint_errors')
            or (name, row['description_md5'], row['original_short'], row['original_long']) not in signed):
            raise ValueError('Source, QA or scope mismatch: ' + name)
        # A reviewed batch may contain explicitly rejected rows. Never bind
        # them as equivalent or let them prevent unrelated verified rows.
        if finding['verdict'] != 'equivalent':
            continue
        # A later source hold must not stop unrelated rows in an older packet.
        if source_held(row) or revision_blocked(row, blocked_revisions()):
            continue
        if requires_scope_review(row['original_short'], row['original_long']):
            raise ValueError('Source, QA or scope mismatch: ' + name)
        warnings = check.get('lint_warnings') or []
        if warnings:
            if (scoped_punctuation(row, check, report_path) or scoped_022_warning(row, check, report_path)
                    or scoped_023_warning(row, check, report_path)):
                finding = dict(finding, note=finding['note'] + ' Source punctuation typo checked separately.')
            elif (name != 'libcrypt1' or finding.get('warning_verdict') != 'literal_false_positive'
                or len(warnings) != 1 or warnings[0].get('rule') != 'number-range-dash'
                or not all(token in row['original_long'] and token in row['candidate_long']
                           for token in ('SHA-2-256', 'SHA-2-512'))):
                raise ValueError('Unreviewed QA warning: ' + name)
        validate(dict(row, language_checked=True))
        verified.append((row, finding, qa_path, report_path))
    return verified


def bind(db, selected_rows, apply=False):
    actions = []
    db.execute('BEGIN IMMEDIATE')
    try:
        for row, finding, qa_path, proof_path in selected_rows:
            name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
            record = db.execute('SELECT item,evidence,status FROM jobs '
                                'WHERE package=? AND source=? AND candidate=?',
                                (name, source, candidate)).fetchone()
            if record is None:
                actions.append((name, 'blocked_candidate_changed'))
                continue
            raw, evidence, status = record
            if status != 'assistant_compared':
                actions.append((name, 'preserved:' + status))
                continue
            item = json.loads(raw)
            if item.get('separate_local_review_report'):
                if (item['separate_local_review_report'] == proof_path.name
                    and item.get('separate_local_review_sha256') == digest(proof_path)
                    and item.get('separate_local_review_qa_sha256') == digest(qa_path)
                    and candidate_sha(item) == candidate):
                    actions.append((name, 'preserved:bound'))
                    continue
                actions.append((name, 'blocked_different_review'))
                continue
            if (item.get('source_sha256') != source
                or candidate_sha(item) != candidate
                or item.get('original_short') != row['original_short']
                or item.get('original_long') != row['original_long']
                or item.get('candidate_short') != row['candidate_short']
                or item.get('candidate_long') != row['candidate_long']
                or item.get('description_md5') != row['description_md5']
                or item.get('live_source_checked')):
                raise ValueError('Changed local row: ' + name)
            item.update(separate_local_review_report=proof_path.name,
                        separate_local_review_sha256=digest(proof_path),
                        separate_local_review_note=finding['note'],
                        separate_local_review_qa_report=str(qa_path.relative_to(ROOT)),
                        separate_local_review_qa_sha256=digest(qa_path))
            if apply:
                changed = db.execute('UPDATE jobs SET item=? WHERE package=? AND source=? '
                                     'AND candidate=? AND status=? AND item IS ? AND evidence IS ?',
                                     (json.dumps(item, ensure_ascii=False), name, source, candidate,
                                      status, raw, evidence)).rowcount
                if changed != 1:
                    raise RuntimeError('CAS failed: ' + name)
            actions.append((name, 'bound' if apply else 'would_bind'))
        if apply:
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
    signed = signed_sources()
    selected_rows = [entry for path in REPORTS for entry in selected(path, signed)]
    db = connect()
    try:
        actions = bind(db, selected_rows, args.apply)
    finally:
        db.close()
    print(json.dumps({'applied': args.apply, 'effect': 'attachment_only',
                      'actions': actions}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
