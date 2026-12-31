#!/usr/bin/env python3
"""Correct fourteen source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'default-jre-headless': '61be31832a2cb43c7e968042afa90a8951b909d99b1a1a831c27d40bea1c946e', 'libunity-scopes-json-def-desktop': 'c63ef9fb8321e4bd9c4ce6142c4447018ce4bd1c8948d56036f8640df8e778fc', 'libunity9': '1e6f7a1b9eb3b67a98b828632ea6fa21cb90450bed4690f35ed6ba78c369d681', 'libc-gconv-modules-extra': '0afaaad81fd6d18f28a12f057c6f3aa81f02a8ce895b129020d082cb832d8f30', 'sqlite3': '8b06fd92d80cf4690e661d24800df4400efa7b0873819594c56a29b8c5ef38d1', 'libpathplan4': 'ad717cd4dcb6986ca9f31bdf2648dff20d1c83489b1bb44dfc0bd844da462805', 'printer-driver-foo2zjs-common': '2b29ade6b7c1aa114df1acb26b3d52c37eaf5243aaa62b124cf5167ec90f2b74', 'libodbc2': '6c6001d84eb128f5aa0ab6bff9baee7b8380b38234f102c0df152f55c749674e', 'libnotify-bin': '8779b51b31c68aef8212aa6fd79bd870fd2815af684c972e5c0da2ed5d37bff7', 'irqbalance': '6df5d5139097315e69106a94d40331cbefca41d133e59d4b0f7280f84a7d1775', 'libdiscover2': 'cd711c3a587e66198b8ed4a31f048a506b4a0484a2de518cc07df97f98715e34', 'mailutils-common': 'c1364c1b8d254f21ae8198c020c3e2939f30c5fd7847e026c289d50dfabf3d28', 'libmodule-implementation-perl': '32b3d30053618c2377264cb67b9ec0cf5d83e791efa955ee66d43f4941f0b6d1', 'libpackage-stash-perl': '16107e5603bb6074b0d33a67efe3c404aaa6836a655ad4b6d0a4843403f13e42'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'default-jre-headless': ('Standardkörmiljö för Java eller kompatibla program (utan grafik)', [
  'Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibla program som rekommenderas för denna arkitektur, vilket är openjdk-25-jre-headless för arm64.',
  'Paketet används som beroende för paket som inte behöver en grafisk skärm vid körning.']),
 'libunity-scopes-json-def-desktop': ('Bindning för att lägga till platser i startpanelen – skrivbordsdefinition', [
  'libunity är ett delat bibliotek som gör det möjligt att kommunicera med startpanelen och lägga till platser i Unity-miljön.',
  'Detta paket innehåller standarddefinitioner för sökområden på skrivbordet.']),
 'libunity9': ('Bindning för att lägga till platser i startpanelen – delat bibliotek', [
  'libunity är ett delat bibliotek som gör det möjligt att kommunicera med startpanelen och lägga till platser i Unity-miljön.',
  'Detta paket innehåller delade bibliotek som används av program.']),
 'libc-gconv-modules-extra': ('GNU C-biblioteket: extra gconv-moduler', [
  'Detta paket tillhandahåller ytterligare moduler för konvertering av teckenuppsättningar i GNU C-bibliotekets gconv-funktion, med stöd för andra kodningar än Latin-1 och UTF-baserade kodningar.']),
 'sqlite3': ('Kommandoradsgränssnitt för SQLite 3', [
  'SQLite är ett C-bibliotek som implementerar en SQL-databasmotor. Program som länkar till SQLite-biblioteket kan få tillgång till SQL-databaser utan att köra en separat RDBMS-process.']),
 'libpathplan4': ('Verktyg för grafritning – pathplan-bibliotek', [
  'Graphviz är en uppsättning verktyg för att rita grafer. Se beskrivningen av paketet graphviz för en fullständig beskrivning.',
  'Detta paket innehåller pathplan-biblioteket.']),
 'printer-driver-foo2zjs-common': ('Skrivardrivrutin för ZjStream-baserade skrivare – gemensamma filer', [
  'foo2zjs är en skrivardrivrutin med öppen källkod för skrivare som använder Zenographics ZjStream-protokoll för sina utskriftsdata, till exempel Minolta magicolor 2200/2300/2430 DL, Minolta Color PageWorks/Pro L och HP LaserJet 1000/1005/1018/1020/1022. Dessa skrivare kallas ofta felaktigt "winskrivare" eller "GDI-skrivare".',
  'Detta paket innehåller de arkitekturoberoende filerna för printer-driver-foo2zjs.']),
 'libodbc2': ('ODBC Driver Manager-bibliotek för Unix', [
  'UnixODBC är en implementation av standarden Open Database Connectivity, ett abstraktionslager för databaser som gör att program kan använda många olika relationsdatabaser via ett enda bibliotek.',
  'Detta paket tillhandahåller unixODBC Driver Manager-biblioteket.']),
 'libnotify-bin': ('Verktyg för att skicka skrivbordsaviseringar till en aviseringsdemon', [
  'Ett bibliotek som skickar skrivbordsaviseringar till en aviseringsdemon enligt specifikationen Desktop Notifications. Aviseringarna kan användas för att informera användaren om en händelse eller visa någon form av information utan att vara i vägen.',
  'Detta paket innehåller binärfilen som skickar aviseringen.']),
 'irqbalance': ('Demon för balansering av avbrott på SMP-system', [
  'En demon som fördelar avbrott mellan flera processorer, vilket kan ge bättre prestanda och I/O-balans på SMP-system. Paketet är särskilt användbart på system med flerkärniga processorer, eftersom avbrott vanligen bara hanteras av den första kärnan.',
  'Observera att irqbalance inte är användbart om du bara har en processorkärna.']),
 'libdiscover2': ('Bibliotek för maskinvaruidentifiering', [
  'libdiscover är ett bibliotek som gör det möjligt att identifiera olika PCI-, PCMCIA- och USB-enheter.']),
 'mailutils-common': ('Gemensamma filer för GNU Mailutils', [
  'GNU Mailutils är ett omfattande och kraftfullt protokolloberoende ramverk för e-post. Det innehåller en rad användbara e-postbibliotek, klienter och servrar.',
  'Dessa filer är gemensamma för alla mailutils-paket och omfattar bland annat lokaldatafiler.']),
 'libmodule-implementation-perl': ('Modul för att läsa in en av flera alternativa implementationer av en modul', [
  'Module::Implementation kapslar in processen att välja en av flera underliggande implementationer av en modul. Det kan användas för att tillhandahålla XS- och rena Perl-implementationer av en modul eller för att läsa in en implementation för ett visst operativsystem eller i andra fall där flera implementationer behövs.',
  'Modulen är bara användbar när alla implementationer är kända i förväg. Om du vill läsa in godtyckliga implementationer behöver du antagligen något som liknar ett insticksmodulssystem.']),
 'libpackage-stash-perl': ('Modul med rutiner för att hantera symboltabeller', [
  'Package::Stash är en Perl-modul som tillhandahåller ett gränssnitt för att hantera stashes (Perls symboltabeller). Dessa operationer behövs ibland, men är ofta besvärliga och lätta att göra fel i.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
