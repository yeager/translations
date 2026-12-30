#!/usr/bin/env python3
"""Compare selected advisory Ubuntu drafts with live Debian sources."""
import json
import textwrap
import time
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate, verify_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
    'python3-spexpy': (
        'Python-gränssnitt för SPEX',
        'SPEX Left LU är ett programpaket som är avsett att exakt lösa osymmetriska '
        'glesa linjära system, Ax = b, där A, b och x innehåller rationella tal. '
        'Paketet utför en vänstersökande LU-faktorisering utan avrundningsfel (REF), '
        'PAQ = LDU, där L och U är heltalsmatriser, D är en diagonalmatris och P '
        'och Q är rad- respektive kolumnpermutationer. Matrisen D behöver aldrig '
        'beräknas explicit och används inte heller. Paketet använder därför endast L och U.'),
    'python3-tvm-ffi': (
        'Öppet ABI och FFI för system för maskininlärning (Python)',
        'Apache TVM FFI är ett öppet ABI och FFI för system för maskininlärning. '
        'Det är en minimal, ramverksoberoende men flexibel öppen konvention med '
        'följande system i åtanke:\n .\n'
        ' * Kärnbibliotek – distribuera ett wheel-paket med stöd för flera ramverk, '
        'Python-versioner och olika språk.\n'
        ' * Kärn-DSL:er – återanvändbart öppet ABI för ramverk och körmiljöer som '
        'exponerar JIT- och AOT-kärnor.\n'
        ' * Ramverk och körmiljöer – en enhetlig utökningspunkt för '
        'ABI-kompatibla bibliotek och DSL:er.\n'
        ' * Infrastruktur för maskininlärning – färdiga bindningar och '
        'interoperabilitet mellan språk.\n'
        ' * Kodagenter – en enhetlig mekanism för att distribuera genererad kod i produktion.\n'
        ' .\nApache TVM FFI-paketet för Python.'),
    'x2gobroker-wsgi': (
        'Sessionsförmedlare för X2Go (WSGI)',
        'X2Go är en serverbaserad datormiljö med\n'
        ' - återupptagning av sessioner\n'
        ' - stöd för låg bandbredd\n'
        ' - stöd för sessionsförmedling\n'
        ' - stöd för montering av masslagring på klientsidan\n'
        ' - stöd för utskrift på klientsidan\n'
        ' - ljudstöd\n'
        ' - autentisering med smartkort och USB-minne\n'
        ' .\nSessionsförmedlaren är ett serververktyg för X2Go som talar om för '
        'X2Go-klienten vilka servrar och sessionstyper i ett terminalserverkluster '
        'som passar bäst för användaren framför X2Go-terminalen.\n'
        ' .\nEn sessionsförmedlare är mest användbar i lastbalanserade '
        'X2Go-serverfarmar.\n'
        ' .\nDetta paket innehåller en Apache2-konfiguration som installerar '
        'X2Go:s sessionsförmedlare som en WSGI-applikation i en körande Apache2 httpd.'),
}


def main():
    source = json.loads((ROOT / 'DDTP-advisory-ubuntu-fallback-072-98427e9b67d1.json').read_text())
    out = []
    for row in source:
        name = row['package']
        if name not in TEXT:
            continue
        if (requires_scope_review(row['original_short'], row['original_long'])
                or RISK.search(row['original_short'] + ' ' + row['original_long'])):
            continue
        assert sha(row['original_short'], row['original_long']) == row['source_sha256']
        try:
            desc, published = verify_description(row, delay=10, with_publication=True)
        except (OSError, RuntimeError) as exc:
            print(name, 'live source deferred', str(exc)[:100], flush=True)
            continue
        short, body = TEXT[name]
        # Wrap individual lines while retaining Debian paragraph markers.
        long = '\n'.join(' .' if p.strip() == '.' else
                         textwrap.fill(p.strip(), 75, initial_indent=' ',
                                       subsequent_indent='   ' if p.startswith(' - ') else ' ',
                                       break_long_words=False, break_on_hyphens=False)
                         for p in body.splitlines())
        item = dict(row, description_id=desc, candidate_short=short, candidate_long=long,
                    language_checked=True, second_pass_checked=True, live_source_checked=True,
                    review_stage='yeager_local', advisory_only=False,
                    review_note='Assistant comparison with live Debian source; Ubuntu text was unreviewed.')
        validate(item)
        if structure_issues(row['original_long'], long) or issues(item):
            print(name, 'structure or language check deferred', flush=True)
            continue
        out.append(item)
        print(name, 'source checked', flush=True)
    if out:
        write_json(ROOT / 'DDTP-ranked-curated-ubuntu-074.json', out)


if __name__ == '__main__':
    main()
