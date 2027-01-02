#!/usr/bin/env python3
"""Recover list line breaks in exact signed fallback drafts, for review only.

The Swedish words and marker tokens are unchanged. Output is an advisory
structured draft and still requires five-tool QA and independent semantics.
"""
import argparse
import hashlib
import json
import re
import textwrap
from pathlib import Path
import sqlite3

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_local_workbench import collapse
from ddtp_offline_fallback import signed_rows
from ddtp_offline_review import SPOOL, used_revisions
from ddtp_queue_correct_worker import sha
from ddtp_source_identity import source_identity
from ddtp_structure_gate import SEPARATOR, source_list_markers, structure_issues

ROOT = Path(__file__).resolve().parent
INLINE = re.compile(r'(?<!\S)([-*+#]) +(?=\S)')
WRAP = dict(width=79, break_long_words=False, break_on_hyphens=False)


def recover_paragraph(source, target):
    markers = [m.group().strip()[0] for m in source_list_markers(source)]
    if not markers:
        if INLINE.search(target):
            return None
        return textwrap.fill(collapse(target), initial_indent=' ',
                             subsequent_indent=' ', **WRAP)
    if re.match(r'^[-*+#] +\S', source):
        return None  # The first line marker needs manual placement.
    matches = list(INLINE.finditer(target))
    if [m.group(1) for m in matches] != markers:
        return None
    lead = collapse(target[:matches[0].start()])
    if not lead:
        return None  # No unambiguous lead/list boundary.
    lines = [textwrap.fill(lead, initial_indent=' ', subsequent_indent=' ', **WRAP)]
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(target)
        body = collapse(target[match.end():end])
        if not body:
            return None
        lines.append(textwrap.fill(body, initial_indent='  ' + markers[index] + ' ',
                                   subsequent_indent='    ', **WRAP))
    result = '\n'.join(lines)
    if collapse(result) != collapse(target):
        return None
    return result


def recover(row):
    source = row['original_long']
    if sha(row['original_short'], source) != row['source_sha256']:
        return None
    if not source_list_markers(source):
        return None
    originals = SEPARATOR.split(source.strip('\r\n'))
    candidates = row['local_paragraphs']
    if len(originals) != len(candidates):
        return None
    parts = [recover_paragraph(en, sv) for en, sv in zip(originals, candidates)]
    if any(part is None for part in parts):
        return None
    target = '\n .\n'.join(parts)
    if structure_issues(source, target):
        return None
    if [collapse(p) for p in SEPARATOR.split(target)] != [collapse(p) for p in candidates]:
        return None
    return dict(row, structured_candidate_long=target,
                structured_source_sha256=row['source_sha256'],
                structured_candidate_sha256=sha(row['local_short'], target),
                advisory_only=True, language_checked=False, second_pass_checked=False,
                provenance='exact signed fallback; list line breaks recovered; unreviewed')


def recover_signed_rows(rows):
    """Repair only exact signed-source list formatting before normal QA."""
    for row in rows:
        repaired = recover(row) if source_list_markers(row['original_long']) else None
        yield repaired or row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--limit', type=int, default=50)
    args = parser.parse_args()
    if not 1 <= args.limit <= 500 or args.output.exists():
        parser.error('limit must be 1..500 and output must not exist')
    verify_indexes()
    release = hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
    signed_sv = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    with sqlite3.connect((SPOOL / 'queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True) as db:
        used = used_revisions(db, release)
    rows = sorted(signed_rows(ROOT), key=lambda r: (r['popcon_rank'], r['package']))
    recovered = []
    for row in rows:
        key = (row['package'], row['source_sha256'])
        identity = source_identity(row)
        if (key in used or (identity and (row['package'], identity) in used)
                or row['description_md5'] in signed_sv):
            continue
        item = recover(row)
        if item:
            item['signed_release_sha256'] = release
            recovered.append(item)
            if len(recovered) == args.limit:
                break
    args.output.write_text(json.dumps(recovered, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(recovered)} advisory list drafts; no QA or semantic approval')


if __name__ == '__main__':
    main()
