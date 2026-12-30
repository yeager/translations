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
 'libkf5wallet5':('Säker och enhetlig lagring för användarlösenord',[
  'Gränssnitt till KWallet, den säkra lagringen av lösenord för hela skrivbordet i KDE-arbetsytor.']),
 'clamav-freshclam':('Antivirusverktyg för Unix – uppdateringsverktyg för virusdatabasen',[
  'Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran är främst avsedd för integrering med e-postservrar och genomsökning av bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar flertrådad demon, paketet clamav en kommandoradsskanner och paketet clamav-freshclam ett verktyg för automatisk uppdatering via internet. Programmen bygger på libclamav, som även annan programvara kan använda.',
  'Detta paket innehåller programmet freshclam och skript för att automatisera uppdateringen av virusdatabasen. Det förutsätter en internetanslutning men kan köras på flera olika sätt för att kompensera för intermittent anslutning.']),
 'aptitude':('Terminalbaserad pakethanterare',[
  'aptitude är en pakethanterare med flera användbara funktioner, bland annat en syntax liknande mutts för flexibel paketmatchning, beständig lagring av användaråtgärder liknande dselect, möjlighet att hämta och visa Debians ändringslogg för de flesta paket samt ett kommandoradsläge liknande apt-get.',
  'aptitude är också år 2000-kompatibelt, inte fettbildande, naturligt rengörande och rumsrent.']),
 'libkf6unitconversion6':('Stöd för enhetsomvandling',[
  'Bibliotek som hjälper program att omvandla värden mellan olika måttenheter.']),
 'libfontbox-java':('Java-bibliotek för teckensnitt',[
  'Apache FontBox är ett verktyg med öppen källkod i Java för att hämta lågnivåinformation från teckensnittsfiler.']),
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
 path=ROOT/'DDTP-signed-qa-fixes-016.json'
 if path.exists():raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Prepared source-compared corrections:',len(out))
if __name__=='__main__':main()
