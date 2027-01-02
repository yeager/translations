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
 'lib64itm1': ('GNU-bibliotek för transaktionsminne (64 bitar)', 'GNU libitm provides transactional memory synchronization.'),
 'lib64quadmath0': ('GCC-bibliotek för matematik med fyrdubbel precision (64 bitar)', '__float128 and Fortran REAL(16).'),
 'lib64readline-dev': ('GNU readline- och history-bibliotek – utvecklingsfiler (64 bitar)', 'Readline user interfaces and history of input lines.'),
 'lib64readline8': ('GNU readline- och history-bibliotek – körningsfiler (64 bitar)', 'Readline user interfaces and history of input lines.'),
 'lib64ubsan1': ('UBSan – kontroll av odefinierat beteende (64 bitar)', 'UndefinedBehaviorSanitizer for C and C++.'),
 'libakonadisearch-dev': ('Bibliotek för Akonadi-sökning – utvecklingsfiler', 'Search in the Akonadi PIM data server.'),
 'libboost-exception1.92-dev': ('Bibliotek för undantag och undantagshantering – utvecklingsfiler', 'Boost Exception hierarchy, handling and error reporting.'),
 'libboost-mpi1.92-dev': ('C++-gränssnitt till Message Passing Interface (MPI) – utvecklingsfiler', 'Boost.MPI C++ interface and collective algorithms.'),
 'libboost-stacktrace1.92-dev': ('Bibliotek för att fånga och skriva ut stackspår – utvecklingsfiler', 'Boost.Stacktrace C++03 call sequence in human-readable form.'),
 'libboost-stacktrace1.92.0': ('Bibliotek för att fånga och skriva ut stackspår', 'Boost.Stacktrace C++03 call sequence in human-readable form.'),
}



def main():
    source = json.loads((ROOT/'DDTP-verified-paragraph-reuse-scan-004.json').read_text())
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
        if name == 'lib64itm1':
            row['candidate_long'] = row['candidate_long'].replace(
                'en process minne', 'minnet i en process')
            row['reuse_adaptation'] = 'Retained GNU library name and synchronization semantics.'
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
    for name,value in [('DDTP-verified-paragraph-reuse-013.json',rows),
                       ('DDTP-verified-paragraph-reuse-013-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
