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
 'libmenu-cache-dev': ('LXDE-implementation av freedesktop-menyns cache – utveckling', 'Menu cache speeds access to freedesktop application menus.'),
 'python3-imobiledevice': ('Python 3-bindningar för kommunikation med iPhone och andra Apple-enheter', 'Native Apple USB protocols without Apple libraries.'),
 'python3-libhfst': ('Övergångspaket för python3-hfst', 'Transitional dummy package can be removed.'),
 'python3-liblinear': ('Python 3-bindningar för LIBLINEAR', 'Linear classifiers and supported methods.'),
 'geany-plugin-gproject': ('Övergångspaket för geany-plugin-projectorganizer', 'Transitional dummy package can be removed.'),
 'libboost-coroutine1.92-dev': ('Kooperativ multitasking i en tråd – Boost.Coroutine', 'Coroutine templates, cooperative switching and Boost.Context.'),
 'libstfl-ruby': ('Ruby-bindningar för biblioteket för strukturerade terminalformulär', 'stfl curses-based widget set for text terminals.'),
 'readline-doc': ('GNU readline- och history-bibliotek – dokumentation och exempel', 'Readline interfaces and history of input lines.'),
 'tk-doc': ('Verktygslåda för Tcl och X11 – manualsidor för standardversionen', 'Tk graphical toolkit and Debian default version dependency.'),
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
    for name,value in [('DDTP-verified-paragraph-reuse-017.json',rows),
                       ('DDTP-verified-paragraph-reuse-017-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
