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
 'libkgantt-dev': ('Bibliotek för Ganttdiagram – utvecklingsfiler', 'ODF Gantt charts for Qt applications.'),
 'libkidentitymanagement-data': ('Bibliotek för hantering av användaridentiteter – datafiler', 'API for managing user identities.'),
 'libkmbox-dev': ('Bibliotek för brevlådor i mbox-format – utvecklingsfiler', 'Qt/KMime C++ API for mbox mailboxes.'),
 'libksmtp-dev': ('Bibliotek för SMTP-data – utvecklingsfiler', 'SMTP API and email transmission.'),
 'libmarco-dev': ('Bibliotek för fönsterhanteraren Marco – utvecklingsfiler', 'Marco is a GTK+ window manager for MATE.'),
 'libmatekbd-dev': ('MATE-bibliotek för tangentbordskonfiguration – utvecklingsfiler', 'Keyboard and graphical interface APIs for MATE.'),
 'libmatemixer-dev': ('Mixerbibliotek för MATE – utvecklingsfiler', 'Abstract mixer API for PulseAudio, ALSA and OSS.'),
 'libmuffin-dev': ('Fönster- och kompositionshanterare – utvecklingsfiler', 'Muffin window manager, GTK+ and Clutter in Cinnamon.'),
 'libondselsolver-dev': ('OndselSolver: sammanställningsvillkor och flerkroppsdynamik – bibliotek', 'FreeCAD 1.0.0 Assembly workbench.'),
 'libsombok-dev': ('Bibliotek för Unicode-textsegmentering – utvecklingsfiler', 'Unicode line breaking and grapheme cluster segmentation.'),
}



def main():
    source = json.loads((ROOT/'DDTP-verified-paragraph-reuse-scan-006.json').read_text())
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
        if name == 'libsombok-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'den standardiserade segmenteringen i', 'den förvalda segmenteringen i')
            row['reuse_adaptation'] = 'Preserved default grapheme cluster segmentation.'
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
    for name,value in [('DDTP-verified-paragraph-reuse-016-v2.json',rows),
                       ('DDTP-verified-paragraph-reuse-016-v2-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
