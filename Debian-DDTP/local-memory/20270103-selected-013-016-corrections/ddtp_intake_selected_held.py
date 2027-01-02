#!/usr/bin/env python3
"""Strict local CAS intake for reviewed selected corrections with current English-only sources.

This never posts to DDTSS. A missing Swedish signed paragraph is expected; the
exact English description and a fresh independent review are mandatory.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

from ddtp_bind_offline_direct_selected import signed_sources
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_import_compared_drafts import local_evidence
from ddtp_import_agent_reviews import bound_separate_review
from ddtp_workbench_semantic_stage import blocked_revisions, revision_blocked, source_held

TOOLS = {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}
ALLOWED = {13, 14, 15}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paths(number):
    if number not in ALLOWED:
        raise ValueError('Unlisted selected batch')
    prefix = f'DDTP-selected-{number:03d}-held-corrected-001'
    if number == 15:
        prefix += '-v2'
    review_name = (f'malin-independent-selected-{number:03d}-held-current-signed'
                   + ('-v2' if number == 15 else '') + '.json')
    return (ROOT / (prefix + '.json'), ROOT / (prefix + '-alla-granskningar.json'),
            ROOT / (prefix + '-lineage.json'), ROOT / (prefix + '-author.json'),
            ROOT / review_name)


def normalized_author(author_path, author, batch, qa_path):
    """Preserve actual per-segment author notes in the downstream evidence schema."""
    author_sha = digest(author_path)
    target = ROOT / ('DDTP-bound-selected-author-' + author_sha + '.json')
    rows = []
    for finding in author['rows']:
        notes = [part['note'].strip() for part in finding['segments']
                 if isinstance(part.get('note'), str) and part['note'].strip()]
        if not notes:
            raise ValueError('Missing author segment notes')
        rows.append(dict(package=finding['package'],
                         source_sha256=finding['source_sha256'],
                         candidate_sha256=finding['candidate_sha256'],
                         finding='semantically_equivalent', note=' '.join(notes)))
    normalized = dict(batch=batch.name, batch_sha256=digest(batch),
                      qa_report=qa_path.name, qa_sha256=digest(qa_path),
                      signed_source_verified=True, timestamp=time.time(),
                      author_report=author_path.name, author_sha256=author_sha, rows=rows)
    if not target.exists():
        try:
            with target.open('x') as out:
                json.dump(normalized, out, ensure_ascii=False, indent=2)
                out.write('\n')
        except FileExistsError:
            pass
    saved = json.loads(target.read_text())
    if any(saved.get(key) != value for key, value in normalized.items() if key != 'timestamp'):
        raise ValueError('Normalized author changed')
    return target


def checked(number, signed, published):
    batch, qa_path, lineage_path, author_path, review_path = paths(number)
    rows = json.loads(batch.read_text())
    qa = json.loads(qa_path.read_text())
    lineage = json.loads(lineage_path.read_text())
    author = json.loads(author_path.read_text())
    review = json.loads(review_path.read_text())
    if (qa.get('batch_sha256') != digest(batch) or qa.get('total') != len(rows)
        or qa.get('all_five_reports_current') != len(rows)
        or set(qa.get('tools', [])) != TOOLS or qa.get('lint_errors') or qa.get('lint_warnings')
        or lineage.get('corrected_batch') != batch.name
        or lineage.get('corrected_batch_sha256') != digest(batch)
        or author.get('batch') != batch.name or author.get('batch_sha256') != digest(batch)
        or author.get('qa_report') != qa_path.name or author.get('qa_sha256') != digest(qa_path)
        or review.get('batch') != batch.name or review.get('batch_sha256') != digest(batch)
        or review.get('qa_report') != qa_path.name or review.get('qa_sha256') != digest(qa_path)
        or review.get('reviewer') != 'separate-agent-malin-role'
        or review.get('signed_source_verified') is not True
        or len(rows) != len(qa['rows']) or len(rows) != len(lineage['rows'])
        or len(rows) != len(author['rows']) or len(rows) != len(review['rows'])):
        raise ValueError('Stale or incomplete selected evidence')
    maps = [{r['package']: r for r in group} for group in
            (qa['rows'], lineage['rows'], author['rows'], review['rows'])]
    if any(len(m) != len(rows) for m in maps) or len({r['package'] for r in rows}) != len(rows):
        raise ValueError('Duplicate selected evidence')
    original = ROOT / lineage['original_batch']
    original_qa = ROOT / lineage['original_qa_report']
    original_review = ROOT / lineage['original_malin_report']
    if (digest(original) != lineage['original_batch_sha256']
        or digest(original_qa) != lineage['original_qa_sha256']
        or digest(original_review) != lineage['original_malin_sha256']):
        raise ValueError('Original lineage changed')
    originals = {r['package']: r for r in json.loads(original.read_text())}
    original_findings = {r['package']: r for r in json.loads(original_review.read_text())['rows']}
    if number == 15:
        old = ROOT / lineage['previous_corrected_batch']
        old_review = ROOT / lineage['previous_malin_report']
        if (digest(old) != lineage['previous_corrected_batch_sha256']
            or digest(old_review) != lineage['previous_malin_sha256']):
            raise ValueError('015 rejected predecessor changed')
        old_rows = {r['package']: r for r in json.loads(old.read_text())}
        old_findings = {r['package']: r for r in json.loads(old_review.read_text())['rows']}
    else:
        old_rows = old_findings = None
    result = []
    for row in rows:
        name = row['package']
        source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
        q, l, a, r = (m[name] for m in maps)
        prior = originals[name]
        if (row['source_sha256'] != source or prior['source_sha256'] != source
            or candidate_sha(prior) != row['previous_candidate_sha256']
            or original_findings[name].get('verdict') != 'incorrect'
            or original_findings[name].get('source_sha256') != source
            or original_findings[name].get('candidate_sha256') != row['previous_candidate_sha256']
            or (name, row['description_md5'], row['original_short'], row['original_long']) not in signed
            or row['description_md5'] in published
            or any(x.get('source_sha256') != source for x in (q, l, a, r))
            or any(x.get('candidate_sha256', x.get('corrected_candidate_sha256')) != candidate
                   for x in (q, l, a, r))
            or l.get('original_candidate_sha256') != row['previous_candidate_sha256']
            or not q.get('all_five_reports_current') or q.get('lint_errors') or q.get('lint_warnings')
            or author.get('reviewer') != 'assistant-author-semantic-review'
            or a.get('verdict') != 'author_compared_historical_source'
            or not a.get('segments') or r.get('verdict') != 'equivalent' or not r.get('note')
            or structure_issues(row['original_long'], row['candidate_long'])
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short'] + ' ' + row['original_long'])
            or triage(row)['issues']
            or source_held(row) or revision_blocked(row, blocked_revisions())):
            raise ValueError('Selected row changed, held, published or unreviewed: ' + name)
        if old_rows is not None:
            if (candidate_sha(old_rows[name]) != l['previous_corrected_candidate_sha256']
                or old_findings[name]['candidate_sha256'] != l['previous_corrected_candidate_sha256']):
                raise ValueError('015 prior candidate changed: ' + name)
            if name == 'libbluray4' and old_findings[name]['verdict'] != 'incorrect':
                raise ValueError('015 correction lacks rejected predecessor')
        validate(dict(row, language_checked=True))
        result.append((row, review_path, qa_path))
    normalized = normalized_author(author_path, author, batch, qa_path)
    bound = []
    for row, proof, qa_path in result:
        source, candidate = row['source_sha256'], candidate_sha(row)
        finding = next(x for x in review['rows'] if x['package'] == row['package'])
        item = dict(row, language_checked=False, second_pass_checked=False,
                    live_source_checked=False, advisory_only=True,
                    current_signed_source_present=True,
                    signed_release_sha256=digest(INDEX / 'InRelease'),
                    provenance='exact current signed English; separately reviewed local correction',
                    local_comparison_report=normalized.name,
                    local_comparison_sha256=digest(normalized),
                    separate_local_review_report=proof.name,
                    separate_local_review_sha256=digest(proof),
                    separate_local_review_note=finding['note'],
                    qa_report=qa_path.name, qa_sha256=digest(qa_path))
        if not local_evidence(item, source, candidate) or not bound_separate_review(item, source, candidate):
            raise ValueError('Downstream evidence cannot bind: ' + row['package'])
        bound.append(item)
    return bound


def plan(db, numbers=(13, 14, 15)):
    signed = signed_sources()
    verify_indexes()
    release = digest(INDEX / 'InRelease')
    published = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    actions = []
    for number in numbers:
        for item in checked(number, signed, published):
            name, source, candidate = item['package'], item['source_sha256'], candidate_sha(item)
            existing = db.execute("SELECT candidate,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                                  (name, source)).fetchall()
            exact = db.execute('SELECT status FROM jobs WHERE package=? AND source=? AND candidate=?',
                               (name, source, candidate)).fetchone()
            if exact:
                actions.append(dict(package=name, action='already_present', status=exact[0]))
            elif existing == [(item['previous_candidate_sha256'], 'assistant_compared')]:
                actions.append(dict(package=name, action='replace', item=item, release=release))
            else:
                actions.append(dict(package=name, action='blocked_cas', current=existing))
    return actions


def apply(db, actions):
    signed = signed_sources()
    verify_indexes()
    published = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    release = digest(INDEX / 'InRelease')
    db.execute('BEGIN IMMEDIATE')
    try:
        for action in actions:
            if action['action'] != 'replace':
                continue
            item = action['item']
            name, source, candidate = item['package'], item['source_sha256'], candidate_sha(item)
            old = item['previous_candidate_sha256']
            if (action.get('release') != release
                or (name, item['description_md5'], item['original_short'], item['original_long']) not in signed
                or item['description_md5'] in published
                or source_held(item) or revision_blocked(item, blocked_revisions())
                or not local_evidence(item, source, candidate)
                or not bound_separate_review(item, source, candidate)):
                raise ValueError('Signed source, hold or evidence changed: ' + name)
            current = db.execute("SELECT candidate,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                                 (name, source)).fetchall()
            if current != [(old, 'assistant_compared')]:
                raise ValueError('CAS changed: ' + name)
            if db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                          (name, source, candidate)).fetchone():
                raise ValueError('Candidate appeared: ' + name)
            if db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status='assistant_compared'",
                          (name, source, old)).rowcount != 1:
                raise ValueError('CAS update failed: ' + name)
            db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,retry) VALUES(?,?,?,?,?,?,'qa_pending',0)",
                       (name, source, candidate, item['popcon_rank'], release,
                        json.dumps(item, ensure_ascii=False)))
        db.commit()
    except Exception:
        db.rollback()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--number', type=int, action='append', choices=sorted(ALLOWED))
    args = parser.parse_args()
    db = connect()
    try:
        actions = plan(db, tuple(args.number or sorted(ALLOWED)))
        if args.apply:
            apply(db, actions)
        print(json.dumps([{k: v for k, v in action.items() if k != 'item'}
                          for action in actions], ensure_ascii=False, indent=2))
    finally:
        db.close()


if __name__ == '__main__':
    main()
