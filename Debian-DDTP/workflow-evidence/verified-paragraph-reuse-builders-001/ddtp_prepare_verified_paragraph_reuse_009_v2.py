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
 'libsbsms-dev': ('Sinusmodellering och syntes i delband (utvecklingsfiler)', 'Subband sinusoidal modeling synthesis, time stretching and pitch scaling.'),
 'python3-plist': ('Python 3-bindningar för Apples binära egenskapslistor och XML-egenskapslistor', 'Apple property list reading and writing, Python bindings.'),
 'svt-av1': ('Scalable Video Technology för AV1 (SVT-AV1-kodare)', 'AV1 encoder library core, VOD and live encoding and decoder research.'),
 'tcl9.0-dev': ('Tcl (Tool Command Language) 9.0 – utvecklingsfiler', 'Tcl 9.0 language, headers and libraries for embedding or extending.'),
 'tcl9.1-dev': ('Tcl (Tool Command Language) 9.1 – utvecklingsfiler', 'Tcl 9.1 language, headers and libraries for embedding or extending.'),
 'android-liblog-dev': ('Gränssnitt till Android NDK:s loggsystem – utvecklingsfiler', 'Android NDK log interface development files.'),
 'libestr-dev': ('Hjälpfunktioner för stränghantering (huvudfiler)', 'libestr string manipulation headers and development files.'),
 'libgcab-dev': ('Bibliotek för hantering av Microsoft Cabinet-filer – utvecklingsfiler', 'Microsoft Cabinet reading and writing.'),
 'libkcalendarutils-dev': ('kcalutils – utvecklingsfiler', 'KCalCore calendar data utility functions.'),
 'libkmime-dev': ('Bibliotek för hantering av MIME-data – utvecklingsfiler', 'MIME email format, character sets, attachments and headers.'),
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
        if name == 'svt-av1':
            row['candidate_long'] = row['candidate_long'].replace('en AV1-kompatibel kodarbibliotekskärna', 'en AV1-kompatibel kärna för ett kodarbibliotek')
            row['reuse_adaptation'] = 'Clarified encoder library core in Swedish.'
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
    for name,value in [('DDTP-verified-paragraph-reuse-009-v2.json',rows),
                       ('DDTP-verified-paragraph-reuse-009-v2-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
