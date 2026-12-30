#!/usr/bin/env python3
"""Prepare source-compared fixes for outstanding signed paragraph findings."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
TEXT = {
    'php8.6-imagick': (
        'Gränssnitt till ImageMagick-biblioteket',
        ' Imagick är ett nativt PHP-tillägg för att skapa och ändra bilder med\n ImageMagick-API:t.',
        'Removed the empty-package paragraph absent from the source.'),
    'gcc-17': (
        'GNU:s C-kompilator',
        ' Detta är GNU:s C-kompilator, en optimerande kompilator för C som är\n förhållandevis portabel.',
        'Removed the unrelated cross-compiler dependency paragraph.'),
    'clamav-doc': (
        'Antivirusverktyg för Unix – dokumentation',
        ' Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran\n är främst avsedd för integrering med e-postservrar och genomsökning av\n bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar\n flertrådad demon, paketet clamav en kommandoradsskanner och paketet\n clamav-freshclam ett verktyg för automatisk uppdatering via internet.\n Programmen bygger på libclamav, som även annan programvara kan använda.\n .\n Det här paketet innehåller dokumentationen för ClamAV-sviten.',
        'Removed the unrelated system-account paragraph; checked package roles against source.'),
}

def main():
    triage = json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())
    findings = {r['package']:r for r in triage['findings']}
    out = []
    for name,(short,long,note) in TEXT.items():
        finding = findings[name]
        if finding['status'] != 'requires_source_review':
            raise ValueError(name+': finding already resolved')
        inventory = ROOT/'.ddtp-signed-qa'/triage['release_sha256']/finding['batch']
        raw = inventory.read_bytes()
        report = json.loads(inventory.with_name(inventory.stem+'-alla-granskningar.json').read_text())
        if report['batch_sha256'] != hashlib.sha256(raw).hexdigest():
            raise ValueError('Stale inventory report')
        row = next(r for r in json.loads(raw) if r['package']==name)
        if (sha(row['original_short'],row['original_long']) != finding['source_sha256']
            or candidate_sha(row) != finding['candidate_sha256']
            or not any(e.get('rule')=='ddtp-paragraph-count' for e in finding['errors'])):
            raise ValueError(name+': evidence changed')
        fixed = dict(row,candidate_short=short,candidate_long=long,
            signed_previous_sha256=candidate_sha(row),previous_sha256=candidate_sha(row),
            signed_inventory=inventory.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
            release_sha256=triage['release_sha256'],advisory_only=True,
            language_checked=True,second_pass_checked=False,review_note=note)
        validate(fixed)
        if structure_issues(row['original_long'],long):
            raise ValueError(name+': structure differs')
        out.append(fixed)
    write_json(ROOT/'DDTP-signed-qa-fixes-012.json',out)
    print('Prepared',len(out),'source-compared corrections')

if __name__ == '__main__':
    main()
