#!/usr/bin/env python3
"""Prepare source-compared fixes for two signed-release paragraph errors."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
TEXT = {
    'bind9': (
        'Internetnamnserver',
        ' Berkeley Internet Name Domain (BIND 9) implementerar en namnserver för\n internetdomäner. BIND 9 är den mest använda namnserverprogramvaran på internet\n och stöds av Internet Software Consortium, www.isc.org.\n .\n Detta paket tillhandahåller servern och tillhörande konfigurationsfiler.',
        'Tog bort det orelaterade stycket om delade bibliotek. Servern och konfigurationsfilerna återges enligt källan.'),
    'clamav-freshclam': (
        'Antivirusverktyg för Unix – verktyg för att uppdatera virusdatabasen',
        ' Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran\n är främst avsedd för integrering med e-postservrar och genomsökning av\n bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar flertrådad\n demon, paketet clamav en kommandoradsskanner och paketet clamav-freshclam\n ett verktyg för automatisk uppdatering via internet. Programmen bygger på\n libclamav, som även annan programvara kan använda.\n .\n Detta paket innehåller programmet freshclam och skript för automatisk\n uppdatering av virusdatabasen. Det kräver en internetanslutning men kan\n köras på olika sätt för att kompensera för intermittent anslutning.',
        'Tog bort det orelaterade stycket om systemkontot. Paketnamn och uppdateringsfunktion har kontrollerats.'),
}

def main():
    status = json.loads((ROOT / 'DDTP-signed-qa-status.json').read_text())
    release = status['release_sha256']
    folder = ROOT / '.ddtp-signed-qa' / release
    inventory = folder / 'DDTP-signed-qa-inventory-015.json'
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
    write_json(ROOT / 'DDTP-signed-qa-fixes-007.json', out)
    print('Prepared source-compared signed corrections', len(out))

if __name__ == '__main__':
    main()
