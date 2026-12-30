#!/usr/bin/env python3
"""Suggest exact paragraph matches from reviewed DDTP batches. Read-only to DDTSS."""
from ddtp_batch_paths import archive_batches, matching_batches
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import tempfile
from ddtp_content_scope import requires_scope_review

ROOT = Path(__file__).resolve().parent


def normalize(text):
    return ' '.join(text.split())


def paragraphs(text):
    return re.split(r'\n[ \t]*\.[ \t]*\n', text.strip())


def build_memory(batches, eligible_archive=None):
    memory = defaultdict(lambda: defaultdict(list))
    for path in batches:
        for row in json.loads(path.read_text(encoding='utf-8')):
            if requires_scope_review(row.get('original_short'),row.get('original_long')):
                continue
            if path.name.startswith('DDTP-archive-yeager-reviewed-'):
                from ddtp_queue_correct_worker import candidate_sha
                identity=(row['package'],row.get('source_sha256'),candidate_sha(row))
                if eligible_archive is None or identity not in eligible_archive:
                    continue
            if not all(row.get(key) is True for key in
                       ('language_checked', 'second_pass_checked', 'live_source_checked')):
                continue
            from ddtp_send_parallel import digest
            if digest(row['original_short'], row['original_long']) != row.get('source_sha256'):
                continue
            source = paragraphs(row['original_long'])
            target = paragraphs(row['candidate_long'])
            if len(source) != len(target):
                continue
            origin = {'batch': path.name, 'package': row['package'],
                      'source_sha256': row['source_sha256']}
            for kind, english, swedish in [('short', row['original_short'], row['candidate_short']),
                                           *(('paragraph', en, sv) for en, sv in zip(source, target))]:
                if normalize(english) and normalize(swedish):
                    memory[(kind, normalize(english))][normalize(swedish)].append((swedish, origin))
    return memory


def reviewed_archive_identities(root):
    """Only reuse hash-bound, separately compared archive revisions with current QA."""
    import hashlib
    from ddtp_queue_correct_worker import candidate_sha
    evidence_path=root/'DDTP-separate-language-reviews.json'
    if not evidence_path.exists():
        return set()
    evidence={(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
              for r in json.loads(evidence_path.read_text())
              if r.get('review_method') in ('separate_source_comparison', 'local_assistant_source_comparison')
              and r.get('review_note') and isinstance(r.get('compared_at'),(int,float))}
    eligible=set()
    for batch in archive_batches(root):
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not report.exists():
            continue
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(batch.read_bytes()).hexdigest():
            continue
        checks={r['package']:r for r in qa.get('rows',[])}
        for row in json.loads(batch.read_text()):
            key=(row['package'],row.get('source_sha256'),candidate_sha(row))
            check=checks.get(row['package'],{})
            if (key in evidence and check.get('source_sha256')==key[1]
                and check.get('candidate_sha256')==key[2]
                and check.get('all_five_reports_current') and not check.get('lint_errors')):
                eligible.add(key)
    return eligible


def lookup(memory, kind, source):
    variants = memory.get((kind, normalize(source)), {})
    if len(variants) != 1:
        return None
    entries = next(iter(variants.values()))
    return {'text': entries[0][0], 'origin': entries[0][1]}


def suggest(rows, memory):
    result = []
    for row in rows:
        if (not row.get('live_source_checked') or
                requires_scope_review(row.get('original_short'),row.get('original_long'))):
            continue
        source = paragraphs(row['original_long'])
        matches = [lookup(memory, 'paragraph', p) for p in source]
        short = lookup(memory, 'short', row['original_short'])
        if short or any(matches):
            result.append({'package': row['package'], 'source_sha256': row['source_sha256'],
                           'popcon_rank': int(row['popcon_rank']), 'short': short,
                           'paragraphs': matches, 'matched_paragraphs': sum(bool(m) for m in matches),
                           'total_paragraphs': len(source), 'requires_language_review': True})
    return sorted(result, key=lambda x: x['popcon_rank'])


def write_suggestions(workbench, output, memory, used):
    rows = [r for r in json.loads(workbench.read_text(encoding='utf-8'))
            if r['package'] not in used]
    result = suggest(rows, memory)
    output.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if output.exists() and output.read_text(encoding='utf-8') == data:
        return len(result)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=output.parent,
                                     delete=False) as handle:
        temp = Path(handle.name)
        handle.write(data)
    temp.replace(output)
    return len(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--workbench', type=Path)
    mode.add_argument('--all', action='store_true')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--output-dir', type=Path, default=ROOT / '.ddtp-reviewed-memory')
    args = parser.parse_args()
    if args.workbench and not args.output:
        parser.error('--workbench requires --output')
    batches = sorted(ROOT.glob('DDTP-batch-*-ready.json'))
    archives = sorted(archive_batches(ROOT))
    used = {r['package'] for pattern in ('DDTP-batch-*-ready.json',
            'DDTP-fullko-qa-*-approved.json', 'DDTP-fullko-qa-*-existing.json',
            'DDTP-archive-yeager-reviewed-[0-9][0-9][0-9].json')
            for path in matching_batches(ROOT, pattern) for r in json.loads(path.read_text(encoding='utf-8'))}
    memory = build_memory(batches+archives, reviewed_archive_identities(ROOT))
    workbenches = (sorted(set(ROOT.glob('DDTP-review-workbench-*.json')) |
                          set(ROOT.glob('DDTP-ubuntu-live-review-*.json')))
                   if args.all else [args.workbench])
    total = 0
    for workbench in workbenches:
        output = (args.output_dir / (workbench.stem + '.json') if args.all else args.output)
        total += write_suggestions(workbench, output, memory, used)
    print(f'{len(workbenches)} workbenches, {total} entries with exact reviewed-memory suggestions')


if __name__ == '__main__':
    main()
