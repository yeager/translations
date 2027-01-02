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
 'libk3b8t64': ('Bibliotek för KDE:s CD/DVD-brännarprogram – körningsfiler', 'K3b interface library and runtime files.'),
 'libx32ubsan1': ('UBSan – kontroll av odefinierat beteende (x32)', 'UBSan detects undefined behavior, x32; C and C++ in body.'),
 'libadwaita-1-dev': ('Utvecklingsfiler för libadwaita', 'libadwaita GTK/GObject mobile application development.'),
 'libsoxr-dev': ('Bibliotek för omsampling i en dimension av hög kvalitet (utvecklingsfiler)', 'SoX resampling library, quality, configurable parameters, API and development files.'),
 'libvo-amrwbenc-dev': ('VisualOn-bibliotek för AMR-WB-kodning (utvecklingsfiler)', 'VisualOn encoder and AMR-WB codec, development files.'),
 'libzimg-dev': ('Bibliotek för skalning och konvertering av färgrymd och bitdjup (utvecklingsfiler)', 'Image scaling, color space and bit depth conversion.'),
 'libgeoip-dev': ('Utvecklingsfiler för GeoIP-biblioteket', 'GeoIP library, country lookup and development files.'),
 'libxvidcore-dev': ('Videokodek med öppen källkod för MPEG-4 (utvecklingsfiler)', 'Xvid MPEG-4 video codec, open source and development files.'),
 'liblilv-dev': ('Bibliotek för enkel användning av LV2-insticksmoduler (utvecklingsfiler)', 'Lilv for LV2 hosts, minimal dependencies and development files.'),
 'libzix-dev': ('Bibliotek med portabilitetsomslag och datastrukturer (utvecklingsfiler)', 'Zix portability wrappers, data structures and development files.'),
 'virtualenvwrapper': ('Tillägg till virtualenv för hantering av flera miljöer', 'virtualenv extensions, multiple environments and dependency isolation.'),
 'libgnome-desktop-3-dev': ('Verktygsbibliotek för GNOME-skrivbordet – utvecklingsfiler (GTK 3)', 'GNOME desktop utility library, include files and static library.'),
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
    for name,value in [('DDTP-verified-paragraph-reuse-003.json',rows),
                       ('DDTP-verified-paragraph-reuse-003-notes.json',notes)]:
        with (ROOT/name).open('x') as out:
            json.dump(value,out,ensure_ascii=False,indent=2);out.write('\n')
    print('Prepared',len(rows),'distinct source candidates')

if __name__ == '__main__':
    main()
