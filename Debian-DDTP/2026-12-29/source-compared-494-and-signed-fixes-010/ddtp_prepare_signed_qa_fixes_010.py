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
    'dash': (
        'POSIX-kompatibelt skal',
        ' Debian Almquist Shell (dash) är ett POSIX-kompatibelt skal som härstammar\n från ash.\n .\n Eftersom det kör skript snabbare än bash och har färre biblioteksberoenden,\n vilket gör det mer robust vid program- eller maskinvarufel, används det som\n standardskal för systemet i Debian.',
        'Tog bort påståendet om låg vikt, som saknas i källan.'),
    'libblkid1': (
        'Bibliotek för identifiering av blockenheter',
        ' Biblioteket blkid låter systemprogram som fsck och mount snabbt och enkelt\n hitta blockenheter via filsystemets UUID eller etikett. Det gör att\n systemadministratörer kan använda ett logiskt namngivningssystem i stället\n för att ange hårdkodade enhetsnamn för filsystem.',
        'Identifiering med UUID eller etikett och logiska namn har jämförts med källan.'),
}

def main():
    status = json.loads((ROOT / 'DDTP-signed-qa-status.json').read_text())
    release = status['release_sha256']
    folder = ROOT / '.ddtp-signed-qa' / release
    inventory = folder / 'DDTP-signed-qa-inventory-000.json'
    raw = inventory.read_bytes()
    report = json.loads(inventory.with_name(inventory.stem + '-alla-granskningar.json').read_text())
    if report['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Inventory report is stale')
    source = {r['package']: r for r in json.loads(raw)}
    findings = {r['package']: r for r in report['rows']}
    semantic = {}
    for line in (ROOT / 'DDTP-signed-semantic-checks.jsonl').read_text().splitlines():
        record = json.loads(line)
        if record.get('release_sha256') == release:
            semantic[record['package']] = record
    out = []
    for name, (short, long, note) in TEXT.items():
        row = source[name]
        if (sha(row['original_short'], row['original_long']) != row['source_sha256']
                or semantic.get(name, {}).get('status') != 'needs_check'
                or semantic[name].get('candidate_sha256') != candidate_sha(row)
                or semantic[name].get('source_sha256') != row['source_sha256']):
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
    write_json(ROOT / 'DDTP-signed-qa-fixes-010.json', out)
    print('Prepared source-compared signed corrections', len(out))

if __name__ == '__main__':
    main()
