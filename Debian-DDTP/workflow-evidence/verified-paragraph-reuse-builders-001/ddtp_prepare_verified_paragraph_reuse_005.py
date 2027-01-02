#!/usr/bin/env python3
"""Prepare locally checked synopses for exact reviewed/signed paragraph reuse."""
import json
import sqlite3
from pathlib import Path

from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions
from ddtp_semantic_hold import semantic_hold
from ddtp_current_description_index import package_index

ROOT = Path(__file__).resolve().parent
SYNOPSES = {
 'libzimg-dev': ('Bibliotek för skalning, färgrymds- och bitdjupskonvertering (utvecklingsfiler)', 'Image scaling and color and bit-depth conversion.'),
 'libhyprlang-dev': ('Snabbt och användarvänligt konfigurationsspråk (utvecklingsfiler)', 'Efficient configuration language for Linux applications.'),
 'libmimalloc-dev': ('Kompakt minnesallokerare för allmänt bruk med hög prestanda (utvecklingsfiler)', 'General purpose allocator, performance and malloc compatibility.'),
 'libspelling-1-dev': ('Utvecklingsfiler för libspelling', 'GTK 4 spellchecking and GNOME editor origins.'),
 'libbcg729-dev': ('Utvecklingsfiler för den ITU G.729-kompatibla ljudkodeken', 'G.729 Annex A, C99, portability and development files.'),
 'libfyaml-dev': ('YAML-tolk och -generator med fullständigt funktionsstöd (headerfiler)', 'YAML parser/emitter, specification and tests, efficiency and limits.'),
 'libwireplumber-0.5-dev': ('Utvecklingsfiler för WirePlumber', 'PipeWire session/policy manager, GObject API and modules.'),
 'libwoff-dev': ('Bibliotek för konvertering av typsnitt till WOFF 2.0 – utvecklingsfiler', 'TTF/WOFF2 conversion, Brotli, CSS and W3C status.'),
 'libzbar-dev': ('Skanner och avkodare för QR-koder och streckkoder (utveckling)', 'Barcode sources and complete supported formats.'),
 'lib32readline-dev': ('GNU readline- och history-bibliotek – utvecklingsfiler (32-bitars)', 'Command-line interfaces and history recall, 32-bit development files.'),
}


def main():
    source = json.loads((ROOT/'DDTP-verified-paragraph-reuse-scan-002.json').read_text())
    current = package_index()
    db = sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro', uri=True)
    blocked = blocked_revisions()
    rows, notes = [], {}
    for item in source:
        name = item['package']
        if name not in SYNOPSES:
            continue
        if (item['description_md5'] not in current.get(name, set())
                or sha(item['original_short'],item['original_long']) != item['source_sha256']
                or db.execute('SELECT 1 FROM jobs WHERE package=? AND source=?',
                              (name,item['source_sha256'])).fetchone()):
            continue
        short,note = SYNOPSES[name]
        row = dict(item, candidate_short=short)
        row['candidate_sha256'] = candidate_sha(row)
        if (source_held(row) or semantic_hold(row) or revision_blocked(row,blocked)
                or structure_issues(row['original_long'],row['candidate_long'])
                or triage(row)['issues']):
            continue
        try:
            validate(dict(row,language_checked=True))
        except ValueError as exc:
            print('Held',name,str(exc))
            continue
        row.update(advisory_only=True,language_checked=False,second_pass_checked=False,
                   live_source_checked=False)
        rows.append(row)
        notes[name]='Compared the exact English and reused paragraphs in context. '+note
    db.close()
    for name,value in [('DDTP-verified-paragraph-reuse-005.json',rows),
                       ('DDTP-verified-paragraph-reuse-005-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
