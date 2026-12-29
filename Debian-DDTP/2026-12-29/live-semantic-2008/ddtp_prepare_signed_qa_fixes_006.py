#!/usr/bin/env python3
"""Correct unrelated paragraphs in two signed source snapshots."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate

ROOT=Path(__file__).resolve().parent
TEXT={
 'gcc-17':('GNU:s C-kompilator',
  ' Detta är GNU:s C-kompilator, en optimerande kompilator för C som är\n förhållandevis portabel.'),
 'clamav-doc':('dokumentation för antivirusverktyg för Unix',
  ' Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran\n är främst avsedd för integrering med e-postservrar och genomsökning av\n bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar\n flertrådad demon, paketet clamav en kommandoradsskanner och paketet\n clamav-freshclam ett verktyg för automatisk uppdatering via internet.\n Programmen bygger på libclamav, som även annan programvara kan använda.\n .\n Detta paket innehåller dokumentationen för ClamAV-sviten.')
}

def main():
 findings=json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())['findings']
 out=[]
 for f in findings:
  if f['package'] not in TEXT or f['status']!='requires_source_review':continue
  rows=json.loads((ROOT/'.ddtp-signed-qa'/f['release_sha256']/f['batch']).read_text())
  r=next(r for r in rows if r['package']==f['package'])
  if sha(r['original_short'],r['original_long'])!=f['source_sha256'] or candidate_sha(r)!=f['candidate_sha256']:
   raise ValueError('Snapshot changed')
  short,long=TEXT[f['package']]
  fixed=dict(r,candidate_short=short,candidate_long=long,previous_sha256=candidate_sha(r),
             advisory_only=True,language_checked=True,second_pass_checked=False,
             review_note='Removed unrelated material and checked source coverage.')
  validate(fixed);out.append(fixed)
 if len(out)!=len(TEXT):raise ValueError('Inventory changed')
 (ROOT/'DDTP-signed-qa-fixes-006.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
