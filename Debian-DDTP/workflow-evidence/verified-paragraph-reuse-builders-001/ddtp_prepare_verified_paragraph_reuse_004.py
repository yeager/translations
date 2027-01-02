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
 'qml-module-org-kde-kio': ('Integrering av QML och KDE Frameworks – KIO', 'QML integration, KDE extras and libkf5declarative.'),
 'libtk9.0': ('Tk-verktygslåda för Tcl och X11 v9.0 – körningsfiler', 'Tk, Tcl, Motif and runtime libraries.'),
 'zopfli': ('Komprimerare kompatibel med zlib (gzip, deflate)', 'Zopfli, zlib compatibility, speed and compression comparisons.'),
 'libimobiledevice-dev': ('Utvecklingsfiler för libimobiledevice', 'Apple USB protocols and independence from Apple libraries.'),
 'liblz-dev': ('Datakomprimerare baserad på LZMA-algoritmen (utveckling)', 'In-memory LZMA compression and decompression, integrity and lzip.'),
 'libtevent-dev': ('Händelseslingebibliotek baserat på talloc – utvecklingsfiler', 'Event loop, timed events, file descriptors, signals and talloc.'),
 'tk9.0': ('Tk-verktygslåda för Tcl och X11 v9.0 – fönsterskal', 'Tk, Tcl, Motif and wish shell.'),
 'libnova-dev': ('Utvecklingsfiler för det astronomiska biblioteket libnova', 'Double precision, celestial mechanics, astrometry and astrodynamics.'),
 'libopenh264-dev': ('OpenH264-videokodek – utvecklingsfiler', 'H.264 encoding and decoding, real-time use and development files.'),
 'libbinio-dev': ('Klassbibliotek för binära I/O-strömmar (utvecklingsfiler)', 'C++ binary streams, hardware independence and arbitrary binary sources.'),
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
        if name == 'libtevent-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'slags händelser,', 'slags händelser:')
            row['reuse_adaptation'] = 'Restored list-introducing colon.'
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
    for name,value in [('DDTP-verified-paragraph-reuse-004-v2.json',rows),
                       ('DDTP-verified-paragraph-reuse-004-v2-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
