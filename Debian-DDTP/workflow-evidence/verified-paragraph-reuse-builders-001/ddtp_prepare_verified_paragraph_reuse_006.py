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
 'lib32readline8': ('GNU readline- och history-bibliotek – körningsbibliotek (32-bitars)', 'Command-line interfaces and history recall, 32-bit runtime libraries.'),
 'libbabl-dev': ('Bibliotek för dynamisk konvertering mellan pixelformat (utvecklingsfiler)', 'Arbitrary pixel formats and creation of new formats.'),
 'libpaper-dev': ('Katalog över pappersstorlekar (utvecklingsfiler)', 'Paper size configuration and recognition.'),
 'libwpe-1.0-dev': ('Grundbibliotek för WPE-porteringen av WebKit – utvecklingsfiler', 'Platform-independent WPE interfaces and graphics integration.'),
 'libwpebackend-fdo-1.0-dev': ('WPE-bakände för FreeDesktop.org – utvecklingsfiler', 'WPE WebKit, Wayland and EGL reference backend.'),
 'qml6-module-org-kde-baloo': ('Ramverk för filsökning och metadatahantering – QML-modul', 'Baloo file indexing and search, optional content indexing.'),
 'tk-dev': ('Verktygslåda för Tcl och X11 (standardversion) – utvecklingsfiler', 'Tk, Tcl, Motif and Debian default version dependency.'),
 'emacs-calfw-howm': ('Övergångspaket för elpa-calfw-howm', 'Transitional dummy package and safe removal.'),
 'leptonica-progs': ('Exempelprogram för bildbehandlingsbiblioteket Leptonica', 'Image operations, transformations, data structures and byte ordering.'),
 'libdee-dev': ('Modell för synkronisering av flera instanser via D-Bus – utvecklingsfiler', 'Shared library for communicating instances over D-Bus.'),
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
    for name,value in [('DDTP-verified-paragraph-reuse-006.json',rows),
                       ('DDTP-verified-paragraph-reuse-006-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
