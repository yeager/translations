#!/usr/bin/env python3
"""Prepare source-matched corrections for three signed DDTP records; no writes to DDTSS."""
import json
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent
FIXES={
 'php8.6-imagick': (
  'Tillhandahåller ett gränssnitt till ImageMagick-biblioteket',
  ' Imagick är ett inbyggt PHP-tillägg för att skapa och ändra bilder med\n ImageMagick-API:t.'),
 'gcc-17': (
  'GNU:s C-kompilator',
  ' Detta är GNU:s C-kompilator, en optimerande kompilator för C som är\n förhållandevis portabel.'),
 'clamav-doc': (
  'Antivirusverktyg för Unix – dokumentation',
  ' Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran\n är främst avsedd för integrering med e-postservrar och genomsökning av\n bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar\n flertrådad demon, paketet clamav en kommandoradsskanner och paketet\n clamav-freshclam ett verktyg för automatisk uppdatering via internet.\n Programmen bygger på libclamav, som även annan programvara kan använda.\n .\n Det här paketet innehåller dokumentationen för ClamAV-sviten.')
}

def main():
 import hashlib
 triage=json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())
 findings={f['package']:f for f in triage['findings'] if f['status']=='requires_source_review'}
 pairs=signed_pairs(); rows=[]
 for name,(short,long) in FIXES.items():
  f=findings[name]; old=pairs[f['description_md5']]
  if old['source_sha256']!=f['source_sha256'] or old['package']!=name:
   raise ValueError('Signed source mismatch: '+name)
  if sum(line.strip()=='.' for line in old['candidate_long'].splitlines()) <= sum(line.strip()=='.' for line in old['original_long'].splitlines()):
   raise ValueError('Expected extra paragraph absent: '+name)
  if long.count('\n .\n')!=old['original_long'].count('\n .\n'):
   raise ValueError('Paragraph mismatch: '+name)
  rows.append(dict(package=name,description_md5=f['description_md5'],
   original_short=old['original_short'],original_long=old['original_long'],
   source_sha256=old['source_sha256'],translation_sha256=candidate_sha(old),
   candidate_short=short,candidate_long=long,release_sha256=triage['release_sha256'],
   advisory_only=True,language_checked=False,second_pass_checked=False))
 out=ROOT/'DDTP-signed-extra-paragraphs-001.json'
 out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print('Prepared',len(rows),'signed-source corrections:',out.name)
if __name__=='__main__': main()
