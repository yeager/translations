#!/usr/bin/env python3
"""Bind real author and independent reviews to untouched structured model_pending rows.

This changes only local queue metadata. It neither votes nor submits to DDTSS.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from ddtp_bind_separate_local_review import validate_binding, review_fields, digest
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_intake_corrected_081 import eligible
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha

TOOLS = {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}


def current_signed(batch, release):
    """Verify exact source text and MD5 in the current signed English index."""
    wanted = {(r['package'], r['description_md5']): r for r in json.loads(batch.read_text())}
    found = set()
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(INDEX / filename):
            row = wanted.get((package, md5))
            if not row or not lines or not lines[0].startswith('Description-en: '):
                continue
            short = lines[0].split(': ', 1)[1]
            long = '\n'.join(lines[1:])
            if (short == row['original_short'] and long == row['original_long']
                    and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5
                    and row.get('signed_release_sha256', release) == release):
                found.add((package, md5))
    if found != set(wanted):
        raise ValueError('Missing or changed signed English source')


def bind(db, rows, findings, qa, review, comparison, release, *, apply=False):
    """Compare and swap only the exact untouched queue item and evidence."""
    actions = []
    db.execute('BEGIN IMMEDIATE')
    try:
        for row in rows:
            name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
            key = (name, source, candidate)
            current = db.execute('SELECT item,evidence,release,status FROM jobs '
                                 'WHERE package=? AND source=? AND candidate=?', key).fetchone()
            if not current:
                actions.append((name, 'missing'))
                continue
            raw, old_evidence, saved_release, status = current
            if status != 'model_pending':
                actions.append((name, 'preserved:'+status))
                continue
            item = json.loads(raw)
            evidence = json.loads(old_evidence or '{}')
            if (saved_release != release or item.get('signed_release_sha256') != release
                    or item.get('description_md5') != row.get('description_md5')
                    or sha(item['original_short'], item['original_long']) != source
                    or candidate_sha(item) != candidate
                    or item['original_short'] != row['original_short']
                    or item['original_long'] != row['original_long']
                    or item['candidate_short'] != row['candidate_short']
                    or item['candidate_long'] != row['candidate_long']
                    or not item.get('structured_list_source_bound')
                    or item.get('local_comparison_report')
                    or item.get('separate_local_review_report')
                    or item.get('live_source_checked')
                    or evidence != {'qa_report': qa.name, 'format_checked': True,
                                    'semantic_review_pending': True}):
                raise ValueError('Changed or previously processed local row: '+name)
            fields = dict(local_comparison_report=comparison.name,
                          local_comparison_sha256=digest(comparison),
                          **review_fields(review, findings[name]))
            item.update(fields)
            if apply:
                changed = db.execute('UPDATE jobs SET item=? WHERE package=? AND source=? '
                                     'AND candidate=? AND status=? AND item IS ? AND evidence IS ? '
                                     'AND release=?',
                                     (json.dumps(item, ensure_ascii=False), *key, 'model_pending',
                                      raw, old_evidence, release)).rowcount
                if changed != 1:
                    raise RuntimeError('CAS failed: '+name)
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
    for name in ('batch', 'qa', 'review', 'comparison'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    rows = list(eligible(args.batch, args.qa, args.comparison))
    if len(rows) != len(json.loads(args.batch.read_text())):
        raise ValueError('Incomplete author comparison')
    author = json.loads(args.comparison.read_text())
    if (author.get('reviewer') in (None, '', 'separate-agent-malin-role')
            or any(not isinstance(r.get('note'), str) or not r['note'].strip()
                   for r in author['rows'])):
        raise ValueError('Missing actual author findings')
    findings = validate_binding(json.loads(args.review.read_text()),
                                digest(args.batch), digest(args.qa), rows)
    report = json.loads(args.qa.read_text())
    from linta_ddtp_batch import LINTER
    revision = subprocess.check_output(['git', '-C', str(LINTER.parent),
                                        'rev-parse', 'HEAD'], text=True).strip()
    if report.get('linter_revision') != revision or set(report.get('tools', [])) != TOOLS:
        raise ValueError('Stale or incomplete five-tool QA')
    verify_indexes()
    release = digest(INDEX/'InRelease')
    current_signed(args.batch, release)
    db = connect()
    try:
        actions = bind(db, rows, findings, args.qa, args.review, args.comparison,
                       release, apply=args.apply)
    finally:
        db.close()
    print(json.dumps({'applied': args.apply, 'actions': actions}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
