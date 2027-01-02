#!/usr/bin/env python3
"""Find complete, exact signed-paragraph reuse drafts in Popcon order.

Outputs are advisory and require the normal source, language and review gates.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import sqlite3
import textwrap
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_local_workbench import collapse, parts
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import source_list_markers, structure_issues

ROOT = Path(__file__).resolve().parent


def english_index(records):
    result = {}
    for md5, _, lines in records:
        if not lines or not lines[0].startswith('Description-en: '):
            continue
        short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
        if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5:
            result[md5] = short, long
    return result


def translation_memory(english, records):
    shorts, paragraphs = collections.defaultdict(set), collections.defaultdict(set)
    translated = set()
    for md5, _, lines in records:
        if md5 not in english or not lines or not lines[0].startswith('Description-sv: '):
            continue
        short, long = english[md5]
        sv_short, sv_long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
        translated.add(md5)
        if sv_short.strip():
            shorts[short].add((sv_short, md5))
        en, sv = parts(long), parts(sv_long)
        if source_list_markers(long) or len(en) != len(sv) or structure_issues(long, sv_long):
            continue
        for a, b in zip(en, sv):
            if len(a) >= 35 and b:
                paragraphs[a].add((b, md5))
    return shorts, paragraphs, translated


def unique_translation(choices):
    values = {text for text, _ in choices}
    if len(values) != 1:
        return None
    return next(iter(values)), sorted(md5 for _, md5 in choices)


def align_final_stop(source, target):
    """Drop an added full stop only after a plain word when source has none."""
    if source.rstrip() and source.rstrip()[-1].isalnum() and re.search(r'(?<![\w.])[\wÅÄÖåäö]+\.$', target):
        return target[:-1]
    return target


def drafts(english, memory, ranked, used_sources):
    shorts, paragraphs, translated = memory
    seen, seen_sources = set(), set()
    for item in sorted(ranked, key=lambda x: (int(x['popcon_rank']), x['paket'])):
        md5, package = item['beskrivnings_md5'], item['paket']
        if md5 in seen or md5 in translated or md5 not in english:
            continue
        short, long = english[md5]
        source = sha(short, long)
        if (source in used_sources or source in seen_sources or source_list_markers(long)
            or requires_scope_review(short, long) or RISK.search(short+' '+long)):
            continue
        short_match = unique_translation(shorts.get(short, set()))
        matches = [unique_translation(paragraphs.get(p, set())) for p in parts(long)]
        if not short_match or not matches or not all(matches):
            continue
        translated = [align_final_stop(a, m[0]) for a, m in zip(parts(long), matches)]
        sv = '\n .\n'.join(textwrap.fill(t, width=78, initial_indent=' ',
                          subsequent_indent=' ', break_long_words=False,
                          break_on_hyphens=False) for t in translated)
        if structure_issues(long, sv):
            continue
        row = dict(package=package, popcon_rank=int(item['popcon_rank']),
                   description_md5=md5, original_short=short, original_long=long,
                   source_sha256=source, candidate_short=short_match[0], candidate_long=sv,
                   reuse_sources=dict(short=short_match[1], paragraphs=[m[1] for m in matches]),
                   advisory_only=True, language_checked=False, second_pass_checked=False,
                   live_source_checked=False)
        row['candidate_sha256'] = candidate_sha(row)
        seen.add(md5)
        seen_sources.add(source)
        yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--limit', type=int, default=500)
    args = parser.parse_args()
    if not 1 <= args.limit <= 500 or (args.output and args.output.exists()):
        parser.error('Invalid limit or output already exists')
    verify_indexes()
    english = english_index(r for name in ('Translation-en.xz', 'Translation-contrib-en.xz')
                            for r in descriptions(INDEX / name))
    memory = translation_memory(english, descriptions(INDEX / 'Translation-sv.bz2'))
    with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
        ranked = list(csv.DictReader(stream, delimiter='\t'))
    db = sqlite3.connect(f'file:{ROOT}/.ddtp-offline-review/queue.sqlite3?mode=ro', uri=True)
    used = {r[0] for r in db.execute('SELECT DISTINCT source FROM jobs')}
    db.close()
    found = list(drafts(english, memory, ranked, used))
    if args.output:
        with args.output.open('x') as out:
            json.dump(found[:args.limit], out, ensure_ascii=False, indent=2)
            out.write('\n')
    print(json.dumps(dict(signed_english=len(english), signed_swedish=len(memory[2]),
                          new_complete_exact_drafts=len(found), exported=min(len(found), args.limit)
                          if args.output else 0)))


if __name__ == '__main__':
    main()
