#!/usr/bin/env python3
"""Read-only discovery of complete exact paragraph matches needing a synopsis."""
import collections
import csv
import json
import sqlite3
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_exact_signed_reuse import english_index, translation_memory, unique_translation
from ddtp_local_workbench import parts
from ddtp_curated_paragraph_memory import independently_reviewed_rows
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import source_list_markers, structure_issues
from ddtp_current_description_index import package_index

ROOT = Path(__file__).resolve().parent


def main():
    verify_indexes()
    english = english_index(r for name in ('Translation-en.xz', 'Translation-contrib-en.xz')
                            for r in descriptions(INDEX / name))
    shorts, paragraphs, translated = translation_memory(english, descriptions(INDEX / 'Translation-sv.bz2'))
    origins = collections.defaultdict(list)
    for row, proof in independently_reviewed_rows(ROOT):
        short, long = row['original_short'], row['original_long']
        sv_short, sv_long = row['candidate_short'], row['candidate_long']
        en_parts, sv_parts = parts(long), parts(sv_long)
        if len(en_parts) != len(sv_parts) or sha(short, long) != proof['source_sha256']:
            continue
        donor = row.get('description_md5')
        if not donor:
            continue
        shorts[short].add((sv_short, donor))
        for en, sv in zip(en_parts, sv_parts):
            if len(en) >= 35 and sv:
                paragraphs[en].add((sv, donor))
                origins[(en, sv)].append(proof)
    db = sqlite3.connect((ROOT / '.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro', uri=True)
    used = {r[0] for r in db.execute('SELECT DISTINCT source FROM jobs')}
    db.close()
    current = package_index()
    with (ROOT / '.ddtp-current-popcon.tsv').open() as f:
        ranked = sorted(csv.DictReader(f, delimiter='\t'), key=lambda r:(int(r['popcon_rank']),r['paket']))
    out, seen = [], set()
    for entry in ranked:
        md5, package = entry['beskrivnings_md5'], entry['paket']
        if md5 in translated or md5 not in english or md5 not in current.get(package, set()):
            continue
        short, long = english[md5]
        source = sha(short, long)
        if (source in used or source in seen or source_list_markers(long)
                or requires_scope_review(short,long) or RISK.search(short+' '+long)):
            continue
        if unique_translation(shorts.get(short, set())):
            continue
        matches = [unique_translation(paragraphs.get(p, set())) for p in parts(long)]
        if not matches or not all(matches):
            continue
        import textwrap
        sv = '\n .\n'.join(textwrap.fill(m[0], width=78, initial_indent=' ',
                            subsequent_indent=' ', break_long_words=False,
                            break_on_hyphens=False) for m in matches)
        if structure_issues(long,sv):
            continue
        refs = [dict(donor_description_md5=m[1], reviewed_origins=origins.get((p,m[0]), []))
                for p,m in zip(parts(long),matches)]
        out.append(dict(package=package, popcon_rank=int(entry['popcon_rank']),
                        description_md5=md5, original_short=short, original_long=long,
                        source_sha256=source, candidate_long=sv, paragraph_provenance=refs,
                        advisory_only=True, requires_synopsis_review=True))
        seen.add(source)
        if len(out)==50:
            break
    with (ROOT/'DDTP-verified-paragraph-reuse-scan-004.json').open('x') as f:
        json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print('Exact paragraph matches needing a new synopsis:',len(out),'(limit 50)')


if __name__ == '__main__':
    main()
