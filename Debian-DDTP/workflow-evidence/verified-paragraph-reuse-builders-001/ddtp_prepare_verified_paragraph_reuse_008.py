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
 'libmodbus-dev': ('Utvecklingsfiler för Modbus-protokollbiblioteket', 'C library for Modbus over serial or Ethernet.'),
 'libsdl3-ttf-dev': ('TrueType-typsnittsbibliotek för Simple DirectMedia Layer 3 – utvecklingsfiler', 'SDL 3 TrueType font library over FreeType.'),
 'libcompfaceg1-dev': ('Bildkomprimering och -dekomprimering för e-posthuvuden (libc6-utveckling)', 'Mail header image compression/decompression, libc6 development.'),
 'libeot-dev': ('Bibliotek för tolkning och konvertering av Embedded OpenType – utveckling', 'Embedded OpenType parsing and conversion.'),
 'libfastjson-dev': ('Snabbt JSON-bibliotek för C – utvecklingsfiler', 'json-c fork focused on performance.'),
 'libgadu-dev': ('Gadu-Gadu-protokollbibliotek – utvecklingsfiler', 'Gadu-Gadu messaging protocol implementation.'),
 'libglibutil-dev': ('Bibliotek med glib-hjälpfunktioner (utvecklingsfiler)', 'Reusable utilities built on glib.'),
 'libkf6baloo-dev': ('Ramverk för filsökning och metadatahantering – utvecklingsfiler', 'Baloo indexing, speed and optional content indexing.'),
 'libkf6contacts-dev': ('Utvecklingsfiler för KContacts', 'KContacts address book data API.'),
 'libmanette-0.2-dev': ('Enkelt GObject-bibliotek för spelkontroller – utvecklingsfiler', 'Game controller API, GDK inspiration and W3C Gamepad draft.'),
}


def main():
    source = json.loads((ROOT/'DDTP-verified-paragraph-reuse-scan-003.json').read_text())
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
        if name == 'libcompfaceg1-dev':
            row['candidate_long'] = row['candidate_long'].replace('X-Face.', 'X-Face:')
            row['reuse_adaptation'] = 'Preserved the mail header colon.'
        if name == 'libeot-dev':
            row['candidate_long'] = row['candidate_long'].replace('andra format.\n .', 'andra format\n .')
            row['reuse_adaptation'] = 'Matched source punctuation.'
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
    for name,value in [('DDTP-verified-paragraph-reuse-008.json',rows),
                       ('DDTP-verified-paragraph-reuse-008-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
