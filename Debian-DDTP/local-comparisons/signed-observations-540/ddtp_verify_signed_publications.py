#!/usr/bin/env python3
"""Verify exact saved Swedish revisions against the signed Forky indexes."""
import hashlib
import json
import time
from collections import Counter, defaultdict
from pathlib import Path
from ddtp_build_debian_fallback import ROOT, INDEX, descriptions, verify_indexes
from ddtp_queue_review_corrected import canon
from ddtp_human_review import digest
from ddtp_autonomous_intake import write_json


def saved_rows(root, *, include_observed=False):
    rows = {}
    journal = root / 'DDTP-archive-yeager-submissions.jsonl'
    saved = {(r['package'], r.get('source_sha256'), r.get('candidate_sha256'))
             for r in (map(json.loads, journal.read_text().splitlines()) if journal.exists() else [])
             if r.get('status') == 'saved_verified'}
    archive = root / 'DDTP-archive-verified-for-publication.json'
    if archive.exists():
        for r in json.loads(archive.read_text()):
            key = (r['package'], digest(r['original_short'], r['original_long']),
                   digest(r['candidate_short'], r['candidate_long']))
            if key[1] == r.get('source_sha256') and key in saved:
                rows[key] = r
    for path in root.glob('DDTP-lokal-språkrättning-[0-9][0-9][0-9].submission.jsonl'):
        accepted = {(r['package'], r['candidate_sha256'])
                    for r in map(json.loads, path.read_text().splitlines())
                    if r.get('status') == 'saved' and not r.get('reconciled_existing_revision')}
        batch = path.with_name(path.name.replace('.submission.jsonl', '.json'))
        if not batch.exists():
            continue
        for r in json.loads(batch.read_text()):
            source = digest(r['original_short'], r['original_long'])
            candidate = digest(r['candidate_short'], r['candidate_long'])
            if source == r.get('source_sha256') and (r['package'], candidate) in accepted:
                rows[(r['package'], source, candidate)] = r
    # Owner edits have their own read-back journal. Only include the exact
    # saved revision, never an attempted edit or a reviewed-but-unsaved draft.
    for path in root.glob('DDTP-*-pending-correction.jsonl'):
        accepted = {(r['package'], r.get('source_sha256'), r.get('candidate_sha256'))
                    for r in map(json.loads, path.read_text().splitlines())
                    if r.get('phase') == 'send' and r.get('status') == 'saved'
                    and r.get('owner_after') == 'yeager'}
        batch = path.with_suffix('.json')
        if not batch.exists():
            continue
        for r in json.loads(batch.read_text()):
            source = digest(r['original_short'], r['original_long'])
            candidate = digest(r['candidate_short'], r['candidate_long'])
            key = (r['package'], source, candidate)
            if source == r.get('source_sha256') and key in accepted:
                rows[key] = r
    # Popcon owner corrections use a separate read-back journal.
    for journal in root.glob('DDTP-popcon-owner-correction-[0-9][0-9][0-9]-submissions.jsonl'):
        batch = journal.with_name(journal.name.replace('-submissions.jsonl', '.json'))
        if not batch.exists():
            continue
        accepted = {(r['package'], r.get('source_sha256'), r.get('candidate_sha256'))
                    for r in map(json.loads, journal.read_text().splitlines())
                    if r.get('status') == 'saved_verified' and r.get('account') == 'yeager'
                    and r.get('owner_after') == 'yeager'}
        for r in json.loads(batch.read_text()):
            source = digest(r['original_short'], r['original_long'])
            candidate = digest(r['candidate_short'], r['candidate_long'])
            key = (r['package'], source, candidate)
            if source == r.get('source_sha256') and key in accepted:
                rows[key] = r
    # Published-description followups have a separate, read-back save journal.
    journal = root / 'DDTP-published-038-followup.jsonl'
    batch = root / 'DDTP-archive-038-followup-corrections.json'
    if journal.exists() and batch.exists():
        accepted = {(r['package'], r.get('source_sha256'), r.get('candidate_sha256'))
                    for r in map(json.loads, journal.read_text().splitlines())
                    if r.get('phase') == 'send' and r.get('account') == 'yeager'
                    and r.get('status') == 'saved_verified'}
        for r in json.loads(batch.read_text()):
            source = digest(r['original_short'], r['original_long'])
            candidate = digest(r['candidate_short'], r['candidate_long'])
            key = (r['package'], source, candidate)
            if source == r.get('source_sha256') and key in accepted:
                rows[key] = r
    journal = root / 'DDTP-office-followup-reviews.jsonl'
    batch = root / 'DDTP-office-followup-001.json'
    if journal.exists() and batch.exists():
        accepted = {(r['package'], r.get('source_sha256'), r.get('candidate_sha256'))
                    for r in map(json.loads, journal.read_text().splitlines())
                    if r.get('account') == 'yeager' and r.get('status') == 'saved_verified'}
        for r in json.loads(batch.read_text()):
            source = digest(r['original_short'], r['original_long'])
            candidate = digest(r['candidate_short'], r['candidate_long'])
            key = (r['package'], source, candidate)
            if source == r.get('source_sha256') and key in accepted:
                rows[key] = r
    # Include the latest read-back owner corrections, whose submission
    # receipts live outside the original archive journal.
    from ddtp_current_submitted_revisions import current_submitted_index
    records, current = current_submitted_index(root)
    for name, row in current.items():
        record = records[name]
        source = digest(row['original_short'], row['original_long'])
        candidate = digest(row['candidate_short'], row['candidate_long'])
        observed = (include_observed and record.get('status') == 'observed_live_verified'
                    and record.get('owner_after') == record.get('account') == 'yeager'
                    and record.get('package') == name
                    and isinstance(record.get('readback_at'), (int, float))
                    and record['readback_at'] > 0)
        if ((record.get('status') == 'saved_verified' or observed) and record.get('description_id')
                and record.get('source_sha256') == source == row.get('source_sha256')
                and record.get('candidate_sha256') == candidate):
            rows[(name, source, candidate)] = row
    apply_owner_corrections(root, rows)
    return rows


def apply_owner_corrections(root, rows):
    """Include verified owner edits and replace older revisions of the same source."""
    for batch in sorted(root.glob('DDTP-*-source-correction-001.json')):
        journal = batch.with_name(batch.stem + '-submissions.jsonl')
        if not journal.exists():
            continue
        accepted = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
                    for r in map(json.loads, journal.read_text().splitlines())
                    if r.get('status') == 'saved_verified' and r.get('account') == 'yeager'}
        for row in json.loads(batch.read_text()):
            source = digest(row['original_short'], row['original_long'])
            candidate = digest(row['candidate_short'], row['candidate_long'])
            key = (row['package'], source, candidate)
            if source != row.get('source_sha256') or key not in accepted:
                continue
            for other in list(rows):
                if other[:2] == key[:2] and other != key:
                    del rows[other]
            rows[key] = row


def text_key(short, long):
    return (' '.join(short.split()), canon(long))


def classify(source_ids, translations, candidate):
    if not source_ids:
        return 'source_not_in_signed_english', []
    exact = [md5 for md5 in source_ids if candidate in translations.get(md5, set())]
    if exact:
        return 'signed_exact', sorted(exact)
    if any(translations.get(md5) for md5 in source_ids):
        return 'signed_other_translation', sorted(source_ids)
    return 'signed_no_swedish', sorted(source_ids)


def main():
    verify_indexes()
    rows = saved_rows(ROOT, include_observed=True)
    names = {key[0] for key in rows}
    english = defaultdict(set)
    for index in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(INDEX / index):
            if package in names and lines and lines[0].startswith('Description-en: '):
                english[(package, text_key(lines[0].split(': ', 1)[1], '\n'.join(lines[1:])))].add(md5)
    wanted = {md5 for ids in english.values() for md5 in ids}
    swedish = defaultdict(set)
    for md5, _, lines in descriptions(INDEX / 'Translation-sv.bz2'):
        if md5 in wanted and lines and lines[0].startswith('Description-sv: '):
            swedish[md5].add(text_key(lines[0].split(': ', 1)[1], '\n'.join(lines[1:])))
    results = []
    for (name, source, candidate), row in rows.items():
        ids = english.get((name, text_key(row['original_short'], row['original_long'])), set())
        status, md5s = classify(ids, swedish, text_key(row['candidate_short'], row['candidate_long']))
        results.append(dict(package=name, source_sha256=source, candidate_sha256=candidate,
                            status=status, description_md5=md5s))
    summary = {
        'checked_at': time.time(), 'release_sha256': hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest(),
        'scope': 'saved and observed revisions against signed Forky main and contrib English, main Swedish',
        'counts': dict(Counter(r['status'] for r in results)), 'total': len(results)}
    write_json(ROOT / 'DDTP-signed-exact-publication.json', dict(summary, rows=results))
    write_json(ROOT / 'DDTP-signed-exact-publication-summary.json', summary)
    print(dict(Counter(r['status'] for r in results)))


if __name__ == '__main__':
    main()
