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
 'libboost-mpi-python1.92-dev': ('C++-gränssnitt till MPI – Python-bindningar', 'Boost.MPI C++ interface and Python bindings.'),
 'libgccjit-13-dev': ('GCC-kompilering vid körning – utvecklingsfiler', 'libgccjit embeddable compilation API.'),
 'libgccjit-14-doc': ('GCC-kompilering vid körning – dokumentation', 'libgccjit embeddable compilation API.'),
 'libguvcview-dev': ('GTK+-gränssnitt för UVC-videovisning – utvecklingsfiler', 'guvcview video capture and viewing on Linux UVC.'),
 'libiptcdata-bin': ('Bibliotek för tolkning av IPTC-metadata – program', 'IPTC metadata parsing, viewing, modification and saving.'),
 'libiptcdata-doc': ('Bibliotek för tolkning av IPTC-metadata – dokumentation', 'IPTC metadata parsing, viewing, modification and saving.'),
 'libjs-handlebars': ('Effektiv hantering av semantiska mallar med Handlebars', 'Handlebars templates, script tag and usage URL.'),
 'libk3b-dev': ('KDE-bibliotek för CD- och DVD-bränning – utvecklingsfiler', 'K3b interface, automatic settings and experienced users.'),
 'libkf5qqc2desktopstyle-dev': ('Qt Quick Controls 2: skrivbordsstil – utvecklingsfiler', 'QML style for QQC2 applications on Plasma.'),
 'libkf6people-dev': ('Utvecklingsfiler för KPeople', 'KPeople unified contacts and QML/Qt Widgets integration.'),
}



def main():
    source = json.loads((ROOT/'DDTP-verified-paragraph-reuse-scan-005.json').read_text())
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
        if name == 'libjs-handlebars':
            row['candidate_long'] = row['candidate_long'].replace(
                'https://handlebarsjs.com/.', 'https://handlebarsjs.com/')
            row['reuse_adaptation'] = 'Preserved source URL and terminal punctuation.'
        if name == 'libkf5qqc2desktopstyle-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'program på Plasma-skrivbordet.', 'program på Plasma-skrivbordet')
            row['reuse_adaptation'] = 'Matched source paragraph punctuation.'
        if name in ('libgccjit-13-dev', 'libgccjit-14-doc'):
            row['candidate_long'] = row['candidate_long'].replace(
                'ett inbäddat delat bibliotek', 'ett inbäddningsbart delat bibliotek')
            row['reuse_adaptation'] = 'Preserved embeddable rather than embedded.'
            import textwrap
            from ddtp_local_workbench import parts
            row['candidate_long'] = '\n .\n'.join(
                textwrap.fill(p, width=78, initial_indent=' ', subsequent_indent=' ',
                              break_long_words=False, break_on_hyphens=False)
                for p in parts(row['candidate_long']))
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
    for name,value in [('DDTP-verified-paragraph-reuse-014-v3.json',rows),
                       ('DDTP-verified-paragraph-reuse-014-v3-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
