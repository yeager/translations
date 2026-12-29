#!/usr/bin/env python3
"""Prepare source-compared fixes for signed-release paragraph errors."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
TEXT = {
    'qml-module-org-kde-kirigami2': (
        'Uppsättning QtQuick-komponenter för mobila enheter',
        ' Kirigami är en uppsättning QtQuick-komponenter som för närvarande riktar sig\n till mobila enheter med både Plasma Mobile och Android som målplattformar. I\n framtiden ska de även rikta sig till skrivbordet. Komponenterna på hög nivå\n gör det möjligt att skapa program som ser bra ut och fungerar bra på både\n mobila enheter och skrivbord och följer Kirigamis riktlinjer för mänskliga\n gränssnitt. De riktar sig till alla som vill skapa ett program med QtQuick\n som huvudsakligt gränssnitt, särskilt för mobila plattformar, utan att lägga\n till många beroenden. De fungerar på flera plattformar, bland annat Plasma\n Mobile, Linux på skrivbordet, Android och Windows.',
        'Tog bort det extra stycket om datafiler och återgav beskrivningen av komponenterna.'),
    'gir1.2-gtksource-300': (
        'GIR-filer för GTK+-komponenten för syntaxmarkering',
        ' libgedit-gtksourceview är ett bibliotek som utökar GtkTextView, GTK:s\n standardkomponent för textredigering på flera rader. Biblioteket lägger till\n stöd för syntaxmarkering, ångra/gör om, inläsning och sparande av filer,\n sökning och ersättning, ett kompletteringssystem, utskrift, visning av\n radnummer och andra funktioner som är typiska för en källkodsredigerare.\n .\n Detta paket innehåller introspektionsinformation för GObject.',
        'Tog bort orelaterade språkfiler och GnomeAutoar. GtkTextView och GObject har kontrollerats.'),
}

def main():
    status = json.loads((ROOT / 'DDTP-signed-qa-status.json').read_text())
    release = status['release_sha256']
    folder = ROOT / '.ddtp-signed-qa' / release
    inventory = folder / 'DDTP-signed-qa-inventory-018.json'
    raw = inventory.read_bytes()
    report = json.loads(inventory.with_name(inventory.stem + '-alla-granskningar.json').read_text())
    if report['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Inventory report is stale')
    source = {r['package']: r for r in json.loads(raw)}
    findings = {r['package']: r for r in report['rows']}
    out = []
    for name, (short, long, note) in TEXT.items():
        row = source[name]
        if (sha(row['original_short'], row['original_long']) != row['source_sha256']
                or not any(e.get('rule') == 'ddtp-paragraph-count'
                           for e in findings[name]['lint_errors'])):
            raise ValueError(name + ': signed finding changed')
        fixed = dict(row, candidate_short=short, candidate_long=long,
            signed_previous_sha256=candidate_sha(row), previous_sha256=candidate_sha(row),
            signed_inventory=inventory.name, signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
            release_sha256=release, advisory_only=True, language_checked=True,
            second_pass_checked=False, review_note=note)
        validate(fixed)
        if structure_issues(fixed['original_long'], long):
            raise ValueError(name + ': structure changed')
        out.append(fixed)
    write_json(ROOT / 'DDTP-signed-qa-fixes-008.json', out)
    print('Prepared source-compared signed corrections', len(out))

if __name__ == '__main__':
    main()
