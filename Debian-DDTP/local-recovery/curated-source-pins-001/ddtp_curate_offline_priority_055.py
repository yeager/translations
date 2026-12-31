#!/usr/bin/env python3
"""Correct nine source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'snmpd': '576d1ac8bb2fc66c50776508586d379946d9f3e7b2057bf07ed4823159559bcc', 'iw': 'e084655838d865a139da132f1b41a3c9fe658aaca1bdef77330c06128d25ebd7', 'liboauth0': 'c9f83740597394b82f49d9f283e33634e06f5e014de2e436e25bee3df1f4f7e2', 'kde-config-screenlocker': 'b9c484bcfd6e882b200dc933d8a0dd69000d19c116ac277251f8db35c4aa5cf8', 'libunity-protocol-private0': '462b1c035929634a52768badf5400e51026a54b4d8aa13bb388df94d0addacaf', 'libwine': '21d24b10f5d188c83559c57cdcebc2ca4a17885a0a901c699b5a5cc4589f2a46', 'libkf5pty-data': 'c26f9abf2d009897db54add7959c7d17f57b6cf46cd9cfd28b58c91a146bcb98', 'wine64': '432511c022fb1989755d2f28fba8e145a418ca01cb03eaa73e8f336762405fff', 'libhashkit2t64': '8369dbc912ab36767b9d7189881cb400319ea03b3badfc3eac14ccfdda492cd0'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'snmpd': ('SNMP-agenter (Simple Network Management Protocol)', [
  'Simple Network Management Protocol (SNMP) tillhandahåller ett ramverk för utbyte av hanteringsinformation mellan agenter (servrar) och klienter.',
  'Net-SNMP-agenten är en daemon som lyssnar efter inkommande SNMP-förfrågningar från klienter och ger svar.']),
 'iw': ('Verktyg för att konfigurera trådlösa Linux-enheter', [
  'Detta paket innehåller kommandoradsverktyget "iw", som gör det möjligt att konfigurera och visa information om trådlösa enheter.',
  'iw bygger på kärngränssnittet nl80211 och stöder de flesta relativt nya maskinvaruenheter. Det äldre verktyget iwconfig, som använder gränssnittet Wireless Extensions, är föråldrat. Vi rekommenderar starkt att man byter till iw och nl80211.']),
 'liboauth0': ('C-bibliotek som implementerar OAuth Core 1.0a API (körtid)', [
  'OAuth (Open Authorization) är ett autentiseringsprotokoll som gör det möjligt för användare att ge en klient, till exempel en tredjepartsapp för Twitter, tillstånd att agera för deras räkning utan att dela sitt lösenord. liboauth tillhandahåller grundläggande funktioner för att specialkoda och koda parametrar enligt OAuth Core 1.0a API samt högnivåfunktioner för att signera förfrågningar eller verifiera signaturer.',
  'Detta paket innehåller de delade biblioteken.']),
 'kde-config-screenlocker': ('KCM-modul för kscreenlocker', [
  'Modul för KDE:s systeminställningar för att konfigurera kscreenlocker.',
  'kscreenlocker kan konfigureras för att stödja PAM-systemet ("Pluggable Authentication Modules") för lösenordskontroll när skärmen låses upp.',
  'PAM är ett flexibelt och konfigurerbart system för användarautentisering som är transparent för programmen. Det finns på FreeBSD, Solaris och Linux (och kanske andra Unix-system).',
  'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ . Trots webbadressen är informationen inte specifik för Linux.',
  'Detta paket innehåller KCM-inställningsmodulen för kscreenlocker.']),
 'libunity-protocol-private0': ('Bindning för att lägga till platser i startpanelen – privat bibliotek', [
  'libunity är ett delat bibliotek som gör det möjligt att kommunicera med startpanelen och lägga till platser i Unity-miljön.',
  'Detta paket innehåller ett bibliotek med det privata protokoll som används mellan libunity och Unity självt.']),
 'libwine': ('Implementering av Windows API – bibliotek', [
  'Wine är en fri implementation av MS-Windows API.',
  'Detta paket tillhandahåller Wine-biblioteket.']),
 'libkf5pty-data': ('Abstraktion för pty', [
  'Tillhandahåller grundfunktioner för att öppna och stänga ett pseudo-TTY-par, tilldela det styrande TTY:t, registrera utmp och ställa in olika terminalattribut.',
  'Detta paket innehåller översättningarna.']),
 'wine64': ('Implementering av Windows API – laddare för 64-bitars binärfiler', [
  'Wine är en fri implementation av MS-Windows API.',
  'Detta paket tillhandahåller laddaren för binärfiler för 64-bitars Windows-program.']),
 'libhashkit2t64': ('Hashfunktioner och algoritmer för libmemcached', [
  'libhashkit är ett litet och trådsäkert klientbibliotek som tillhandahåller en samling användbara hashalgoritmer. libhashkit distribueras tillsammans med libmemcached.',
  'Detta paket tillhandahåller det delade biblioteket libhashkit.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
