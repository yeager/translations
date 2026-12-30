#!/usr/bin/env python3
"""Suggest exact source matches from locally compared DDTP revisions.

Output is advisory only. No account review, submission, or approval is performed.
"""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from ddtp_batch_paths import archive_batches
from ddtp_content_scope import requires_scope_review
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_reviewed_memory import normalize, paragraphs
from ddtp_structure_gate import structure_issues

ROOT = Path(__file__).resolve().parent


def add(memory, kind, source, target, origin):
    key = (kind, normalize(source))
    if key[1] and normalize(target):
        memory[key].setdefault(normalize(target), (target, origin))


def match(memory, kind, source):
    variants = memory.get((kind, normalize(source)), {})
    if len(variants) != 1:
        return None
    target, origin = next(iter(variants.values()))
    return dict(text=target, origin=origin)


def build(root):
    evidence = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
                for r in json.loads((root / 'DDTP-separate-language-reviews.json').read_text())
                if r.get('review_method') in ('local_assistant_source_comparison',
                                               'separate_source_comparison')
                and r.get('review_note') and isinstance(r.get('compared_at'), (int, float))}
    memory = defaultdict(dict)
    used = set()
    for batch in archive_batches(root):
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        if not report.exists():
            continue
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
            continue
        checks = {r['package']: r for r in qa.get('rows', [])}
        for row in json.loads(raw):
            key = (row['package'], row.get('source_sha256'), candidate_sha(row))
            check = checks.get(row['package'], {})
            if (key not in evidence or check.get('source_sha256') != key[1]
                    or check.get('candidate_sha256') != key[2]
                    or not check.get('all_five_reports_current') or check.get('lint_errors')
                    or sha(row['original_short'], row['original_long']) != key[1]
                    or requires_scope_review(row['original_short'], row['original_long'])):
                continue
            source, target = paragraphs(row['original_long']), paragraphs(row['candidate_long'])
            if len(source) != len(target):
                continue
            used.add((key[0], key[1]))
            origin = dict(batch=batch.name, package=key[0], source_sha256=key[1],
                          candidate_sha256=key[2])
            add(memory, 'short', row['original_short'], row['candidate_short'], origin)
            for en, sv in zip(source, target):
                add(memory, 'paragraph', en, sv, origin)
    return memory, used


def suggestions(rows, memory, used):
    for row in rows:
        key = (row['package'], row['source_sha256'])
        if (key in used or not row.get('live_source_checked')
                or sha(row['original_short'], row['original_long']) != key[1]
                or requires_scope_review(row['original_short'], row['original_long'])):
            continue
        short = match(memory, 'short', row['original_short'])
        parts = [match(memory, 'paragraph', p) for p in paragraphs(row['original_long'])]
        if not short or not all(parts):
            continue
        long = '\n .\n'.join(p['text'] for p in parts)
        if structure_issues(row['original_long'], long):
            continue
        yield dict(package=key[0], source_sha256=key[1], popcon_rank=row['popcon_rank'],
                   candidate_short=short['text'], candidate_long=long,
                   provenance=dict(short=short['origin'], paragraphs=[p['origin'] for p in parts]),
                   advisory_only=True, requires_context_review=True,
                   language_checked=False, second_pass_checked=False)


def partial_suggestions(rows, memory, used):
    """Return exact paragraph hints, never a completed translation."""
    for row in rows:
        key = (row['package'], row['source_sha256'])
        if (key in used or not row.get('live_source_checked')
                or sha(row['original_short'], row['original_long']) != key[1]
                or requires_scope_review(row['original_short'], row['original_long'])):
            continue
        source = paragraphs(row['original_long'])
        hits = [dict(index=i, source_text=p, **hit) for i, p in enumerate(source)
                if (hit := match(memory, 'paragraph', p))]
        if hits:
            yield dict(package=key[0], source_sha256=key[1], popcon_rank=row['popcon_rank'],
                       original_short=row['original_short'],
                       total_paragraphs=len(source), paragraph_hints=hits,
                       short_hint=match(memory, 'short', row['original_short']),
                       advisory_only=True, requires_context_review=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workbench', type=Path, default=ROOT/'DDTP-review-workbench-ubuntu-current-signed.json')
    parser.add_argument('--output', type=Path, default=ROOT/'DDTP-exact-source-memory-advisory.json')
    parser.add_argument('--partial-output', type=Path, default=ROOT/'DDTP-exact-source-memory-hints.json')
    args = parser.parse_args()
    memory, used = build(ROOT)
    workbench = json.loads(args.workbench.read_text())
    rows = sorted(suggestions(workbench, memory, used),
                  key=lambda r: (r['popcon_rank'], r['package']))
    hints = sorted(partial_suggestions(workbench, memory, used),
                   key=lambda r: (r['popcon_rank'], r['package']))
    from ddtp_autonomous_intake import write_json
    write_json(args.output, rows)
    write_json(args.partial_output, hints)
    print(f'{len(used)} source-compared revisions, {len(memory)} memory keys, '
          f'{len(rows)} full exact-match advisory drafts, {len(hints)} paragraph-hint rows')


if __name__ == '__main__':
    main()
