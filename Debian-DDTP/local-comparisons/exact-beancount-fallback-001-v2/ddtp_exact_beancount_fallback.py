#!/usr/bin/env python3
"""Create two advisory drafts from exact current Beancount English sources."""
import json
import re
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_autonomous_intake import write_json
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes

ROOT=Path(__file__).resolve().parent
COMMON='A double-entry bookkeeping computer language that lets you define financial transaction records in a text file, read them in memory, and generate a variety of reports from them.'
MODULE='This package provides the underlying Python modules for beancount, allowing you to write your own scripts to manipulate your ledger files.'
COMMON_SV=' Ett programspråk för dubbel bokföring som låter dig definiera finansiella transaktioner i en textfil, läsa in dem i minnet och skapa olika rapporter utifrån dem.'
MODULE_SV=' Det här paketet innehåller Beancounts underliggande Python-moduler, så att du kan skriva egna skript för att hantera dina huvudboksfiler.'
PATTERNS={
 'beancount':('Double-entry accounting from text files',[COMMON],
              'Dubbel bokföring från textfiler',[COMMON_SV]),
 'python3-beancount':('Double-entry accounting from text files - Python module',[COMMON,MODULE],
                      'Dubbel bokföring från textfiler – Python-modul',[COMMON_SV,MODULE_SV])}

def build(rows, signed_sources):
    result=[]
    for row in rows:
        pattern=PATTERNS.get(row['package'])
        if not pattern or (row['original_short'],row['original_paragraphs']) != (pattern[0],pattern[1]):
            continue
        original_long=signed_sources.get(row['description_md5'])
        if not original_long or [re.sub(r'\s+',' ',part).strip() for part in
              original_long.split('\n .\n')] != row['original_paragraphs']:
            continue
        candidate_long='\n .\n'.join(textwrap.fill(p.strip(),width=78,
            initial_indent=' ',subsequent_indent=' ',break_long_words=False,
            break_on_hyphens=False) for p in pattern[3])
        result.append(dict(package=row['package'],popcon_rank=row['popcon_rank'],
            description_md5=row['description_md5'],original_short=row['original_short'],
            original_long=original_long,source_sha256=sha(row['original_short'],original_long),
            candidate_short=pattern[2],candidate_long=candidate_long,
            provenance='exact_beancount_fallback_v1',advisory_only=True,
            language_checked=True,second_pass_checked=False,live_source_checked=False,
            signed_source_checked=True))
    return result

if __name__=='__main__':
    rows=json.loads((ROOT/'DDTP-debian-fallback-088-utkast.json').read_text())
    verify_indexes()
    wanted={r['description_md5'] for r in rows if r['package'] in PATTERNS}
    sources={}
    for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
        for md5,package,lines in descriptions(path):
            if md5 in wanted and lines and lines[0].startswith('Description-en: '):
                sources[md5]='\n'.join(lines[1:])
    write_json(ROOT/'DDTP-exact-beancount-fallback-001.json',build(rows,sources))
