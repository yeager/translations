#!/usr/bin/env python3
"""Find full exact signed/reviewed-memory matches for unqueued signed sources.

Read-only discovery. Donor references remain explicit and require fresh local
context review, five-tool QA and normal guarded intake.
"""
import collections
import csv
import hashlib
import json
import sqlite3
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_exact_signed_reuse import english_index, translation_memory, unique_translation
from ddtp_local_workbench import parts
from ddtp_curated_paragraph_memory import independently_reviewed_rows
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import source_list_markers, structure_issues
from ddtp_advisory_triage import triage
from ddtp_send_parallel import validate

ROOT = Path(__file__).resolve().parent


def main():
    verify_indexes()
    english = english_index(r for name in ('Translation-en.xz', 'Translation-contrib-en.xz')
                            for r in descriptions(INDEX / name))
    shorts, paragraphs, translated = translation_memory(english, descriptions(INDEX / 'Translation-sv.bz2'))
    # Preserve the origin of each unique target. A disagreement suppresses reuse.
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
        origins[('short', short, sv_short)].append(proof)
        for en, sv in zip(en_parts, sv_parts):
            if len(en) >= 35 and sv:
                paragraphs[en].add((sv, donor))
                origins[('paragraph', en, sv)].append(proof)
    db = sqlite3.connect((ROOT / '.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro', uri=True)
    used = {r[0] for r in db.execute('SELECT DISTINCT source FROM jobs')}
    db.close()
    with (ROOT / '.ddtp-current-popcon.tsv').open() as f:
        ranked = sorted(csv.DictReader(f, delimiter='\t'), key=lambda r:(int(r['popcon_rank']),r['paket']))
    found, seen = [], set()
    for entry in ranked:
        md5, package = entry['beskrivnings_md5'], entry['paket']
        if md5 in translated or md5 not in english:
            continue
        short, long = english[md5]
        source = sha(short, long)
        if (source in used or source in seen or source_list_markers(long)
                or requires_scope_review(short,long) or RISK.search(short+' '+long)):
            continue
        sm = unique_translation(shorts.get(short, set()))
        pm = [unique_translation(paragraphs.get(p, set())) for p in parts(long)]
        if not sm or not pm or not all(pm):
            continue
        import textwrap
        sv = '\n .\n'.join(textwrap.fill(m[0], width=78, initial_indent=' ',
                     subsequent_indent=' ', break_long_words=False, break_on_hyphens=False) for m in pm)
        row = dict(package=package, popcon_rank=int(entry['popcon_rank']), description_md5=md5,
                   original_short=short, original_long=long, source_sha256=source,
                   candidate_short=sm[0], candidate_long=sv, advisory_only=True,
                   language_checked=False, second_pass_checked=False, live_source_checked=False)
        row['candidate_sha256'] = candidate_sha(row)
        if structure_issues(long,sv) or triage(row)['issues']:
            continue
        try:
            validate(dict(row,language_checked=True))
        except ValueError:
            continue
        refs = []
        for kind, en, match in [('short',short,sm), *[('paragraph',p,m) for p,m in zip(parts(long),pm)]]:
            refs.append(dict(kind=kind, donor_description_md5=match[1],
                reviewed_origins=origins.get((kind,en,match[0]), [])))
        row['reuse_provenance'] = refs
        found.append(row)
        seen.add(source)
        if len(found) == 50:
            break
    output = ROOT/'DDTP-verified-memory-reuse-scan-001.json'
    with output.open('x') as out:
        json.dump(found,out,ensure_ascii=False,indent=2);out.write('\n')
    print(json.dumps(dict(signed_english=len(english),signed_swedish=len(translated),
          used_sources=len(used),candidate_count=len(found),limit=50)))
if __name__ == '__main__':
    main()
