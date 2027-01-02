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
 'libkidentitymanagement-dev': ('Bibliotek för hantering av användaridentiteter – utvecklingsfiler', 'API for managing user identities.'),
 'libkpimtextedit-dev': ('libkpimtextedit – utvecklingsfiler', 'PIM text editor and rich text builders for HTML and BBCODE.'),
 'liblognorm-dev': ('Bibliotek för normalisering av loggar – utvecklingsfiler', 'Event and log normalization in real time.'),
 'libmediaart-2.0-dev': ('Bibliotek för mediebildsextrahering och cachehantering – utvecklingsfiler', 'Media art extraction and cache management.'),
 'android-libziparchive-dev': ('Bibliotek för ZIP-arkiv – utvecklingsfiler', 'Android SDK ZIP archive creation and manipulation APIs.'),
 'kquickimageeditor-dev': ('Komponenter för bildredigering – utvecklingsfiler', 'QtQuick image editing components plugin.'),
 'libakonadicalendar-dev': ('akonadi-calendar – utvecklingsfiler', 'Akonadi calendar item integration helpers.'),
 'libbamf3-dev': ('Bibliotek för fönstermatchning – utvecklingsfiler', 'Bamf application window matching, DBus daemon and C wrapper.'),
 'libeventviews-dev': ('KDE PIM: händelsehantering – utvecklingsfiler', 'Event creator for KDE PIM.'),
 'libiptcdata0-dev': ('Bibliotek för att tolka IPTC-metadata – utvecklingsfiler', 'IPTC metadata parsing, viewing, modification and saving.'),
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
        if name == 'libkpimtextedit-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'så kallade rich text-byggare', 'så kallade rich text-byggare')
        if name == 'libmediaart-2.0-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'hantera, extrahera och bearbeta\n cacheminnen för mediebilder',
                'extrahera mediebilder samt hantera och bearbeta\n tillhörande cacheminnen')
            row['reuse_adaptation'] = 'Clarified media art extraction and cache handling.'
        if name == 'libbamf3-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'Det förenklar programmets\n matchningsproblem med en enkel DBus-demon och ett C-omslagsbibliotek.',
                'Det förenklar matchningen av program med en enkel DBus-demon\n och ett C-omslagsbibliotek.')
            row['reuse_adaptation'] = 'Clarified application matching.'
        if name in ('libbamf3-dev', 'libmediaart-2.0-dev'):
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
    for name,value in [('DDTP-verified-paragraph-reuse-010-v3.json',rows),
                       ('DDTP-verified-paragraph-reuse-010-v3-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
