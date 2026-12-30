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
 'libsystemd-shared':('Systemds interna delade bibliotek',[
  'Detta interna delade bibliotek innehåller gemensam kod som används av flera systemd-komponenter. Syftet är att minska minnes- och diskutrymmesanvändningen. Biblioteket är inte avsett för allmän användning och har inget stabilt API eller ABI.']),
 'libpopt0':('Bibliotek för att tolka kommandoradsparametrar',[
  'Popt påverkades starkt av funktionerna getopt() och getopt_long() men stöder mer avancerad argumentutvidgning. Det kan tolka godtyckliga fält av typen argv[] och automatiskt ställa in variabler utifrån kommandoradsargument. Det stöder också alias för kommandoradsargument via konfigurationsfiler och innehåller hjälpfunktioner för att tolka godtyckliga strängar till argv[]-fält enligt skalets regler.',
  'Paketet innehåller körningsbiblioteket och lokaldata.']),
 'libpam-modules-bin':('Hjälpprogram för pluggbar autentisering med PAM',[
  'Paketet innehåller hjälpprogram som används av standarduppsättningen PAM-moduler i paketet libpam-modules.']),
 'librtmp1':('Verktyg för RTMP-strömmar – delat bibliotek',[
  'Ett litet verktyg för att spara medieinnehåll som strömmas via RTMP-protokollet, till exempel BBC:s iPlayer-strömmar i hög kvalitet. Om du anger en RTMP-URL skapas en flv-fil som kan spelas upp eller konverteras med vanliga verktyg.',
  'Paketet innehåller de delade biblioteken och de headerfiler som behövs av program som använder librtmp.']),
}

def main():
 release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
 folder=ROOT/'.ddtp-signed-qa'/release
 semantic={r['package']:r for r in map(json.loads,(ROOT/'DDTP-signed-semantic-checks.jsonl').read_text().splitlines()) if r['status']=='needs_check'}
 findings={}
 for inv in sorted(folder.glob('DDTP-signed-qa-inventory-*.json')):
  if '-alla-' in inv.name or '-lint' in inv.name or '-terminologi' in inv.name:continue
  for r in json.loads(inv.read_text()):
   f=semantic.get(r['package'])
   if f and f['source_sha256']==r['source_sha256'] and f['candidate_sha256']==candidate_sha(r):
    findings[r['package']]=dict(f,batch=inv.name)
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
   review_note='Assistant compared English and Swedish and corrected terminology, grammar and technical descriptions.')
  validate(row)
  assert not structure_issues(old['original_long'],long) and not issues(row)
  out.append(row)
 path=ROOT/'DDTP-signed-qa-fixes-018.json'
 if path.exists():raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Prepared source-compared corrections:',len(out))
if __name__=='__main__':main()
