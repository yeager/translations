#!/usr/bin/env python3
"""Compare signed source and Swedish text for five extra-paragraph findings."""
import hashlib
import json
import textwrap
from pathlib import Path
from ddtp_signed_qa_triage import collect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
TEXT={
 'clamav-doc':('Antivirusverktyg för Unix – dokumentation',[
  'Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran är främst avsedd för integrering med e-postservrar och genomsökning av bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar flertrådad demon, paketet clamav en kommandoradsskanner och paketet clamav-freshclam ett verktyg för automatisk uppdatering via internet. Programmen bygger på libclamav, som även annan programvara kan använda.',
  'Detta paket innehåller dokumentationen för ClamAV-sviten.']),
}

def main():
 release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
 folder=ROOT/'.ddtp-signed-qa'/release
 findings={f['package']:f for f in collect(folder)}
 out=[]
 for name,(short,paras) in TEXT.items():
  f=findings[name]; inv=folder/f['batch']; raw=inv.read_bytes()
  old=next(r for r in json.loads(raw) if r['package']==name)
  assert sha(old['original_short'],old['original_long'])==f['source_sha256']
  assert candidate_sha(old)==f['candidate_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(old,candidate_short=short,candidate_long=long,
   signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
   signed_inventory=inv.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
   release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
   review_note='Assistant compared English and Swedish and removed unsupported extra paragraphs.')
  validate(row)
  assert not structure_issues(old['original_long'],long) and not issues(row)
  out.append(row)
 path=ROOT/'DDTP-signed-qa-fixes-017.json'
 if path.exists():raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Prepared source-compared corrections:',len(out))
if __name__=='__main__':main()
