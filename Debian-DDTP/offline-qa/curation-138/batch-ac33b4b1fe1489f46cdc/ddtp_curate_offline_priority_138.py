#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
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

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'sg3-utils-udev': 'ec3230c951b4f3b3552ab9e349ce5b3d213b818ea7d90403443251dfa7c0cc1d', 'node-inflight': '2d8e1d28d07d3e9c46a293d3c26d3d098b913e36e87bc9ce0d3e715037524116', 'wvdial': 'b413cc96d2376dc73718bae20d7a2596d53fe1b338cd057c27751e918d6b8357', 'clamfs': 'fb0106cd4fcd34c2a8fab6b59956e79ffadaf50a8420e4bcd10467c0e3b51c59', 'libgeographiclib26': '1aedae40493c4979f4a8a1f77d3059ab781b3a699c6f003562297607d2a010b9', 'libopentest4j-java': 'f54b231ce1e070f3595beb36eac68bda2004f01a6e2506d233c68f3a54194b9c', 'neverball-data': '7b445e6e4b34f38525a0a57b01f9af376268d0dc2d3cca730b0628b453f608ad', 'opal-prd': '9566a5fd1325f2202c429784380e63fb17b9fc24089e4c1177365597a912e4f8', 'r-cran-mockr': '61cac09aae3d917510b09110cf54aa0f970f1ea77ebd125def56e9d23138d6bd', 'tango-common': '8dfcaa819c13ab07e8eee9412ebc8dc362f3b9e23874d88fef126a25777462b5'}  # gitleaks:allow - public source SHA256
TEXT = {'sg3-utils-udev': ['verktyg för enheter som använder SCSI-kommandon (udev-regler)', ['De flesta operativsystem har gränssnitt för SCSI-genompassning som låter program i användarrymden skicka SCSI-kommandon till en enhet och hämta svaret. Med SCSI to ATA Translation (SAT) kan många ATA-diskar numera behandla SCSI-kommandon. Vanligen implementerar varje verktyg i paketet ett SCSI-kommando. Se utkastet till standarder på www.t10.org för definitioner av SCSI-kommandon och SAT. ATA-kommandon definieras i standardutkasten på www.t13.org . För en förteckning över vilka SCSI- och ATA-kommandon och verktygsnamn som motsvarar varandra, se filen COVERAGE.', 'udev-regler som hör till verktygen i paketet sg3-utils.']], 'node-inflight': ['lägg till återanrop för pågående begäranden för att undvika asynkron duplicering', ['Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'wvdial': ['intelligent uppringare för Point-to-Point-protokollet', ['WvDial ger upp en del av flexibiliteten hos program som ”chat” för att göra konfigurering av uppringning enklare. Med WvDial identifieras modem automatiskt och bara tre ytterligare parametrar behövs, nämligen telefonnummer, användarnamn och lösenord. WvDial kan ringa upp med de flesta modem och logga in på de flesta servrar utan annan hjälp.', 'I synnerhet behövs inget ”chat-skript” för att hantera de vanligaste situationerna.']], 'clamfs': ['FUSE-filsystem med virusskanning vid åtkomst', ['ClamFS är ett FUSE-baserat filsystem i användarrymden för Linux med antiviruskontroll av filer vid åtkomst genom clamd-demonen. Clamd (clamav-daemon) är en filskanningstjänst som utvecklats av ClamAV-projektet.']], 'libgeographiclib26': ['C++-bibliotek för geodetiska problem – delat bibliotek', ['GeographicLib är en liten uppsättning C++-klasser för att konvertera mellan geografiska, UTM-, UPS-, MGRS-, geocentriska och lokala kartesiska koordinater, för geoideberäkningar och för beräkning av geodeter. Det är en lämplig ersättning för de kärnfunktioner som tillhandahålls av NGA Geotrans.', 'Detta paket innehåller det delade GeographicLib-biblioteket som används av program vid körning.']], 'libopentest4j-java': ['Open Test Alliance API', ['Ett projekt med öppen källkod som tillhandahåller en minimal gemensam grund för testbibliotek på JVM. Projektets främsta mål är att låta testramverk som JUnit, TestNG och Spock och assertionsbibliotek från tredje part som Hamcrest och AssertJ använda en gemensam uppsättning undantag som IDE:er och byggverktyg kan hantera enhetligt i alla testscenarier, till exempel för att hantera misslyckade assertioner och antaganden samt visualisera testkörning i IDE:er och rapporter.']], 'neverball-data': ['datafiler för Neverball', ['I traditionen från Marble Madness och Super Monkey Ball låter Neverball dig styra en rullande boll genom farliga områden. Balansera på smala broar, navigera i labyrinter, åk på rörliga plattformar och undvik påfösare och skjutare för att nå målet. Tävla mot klockan för att samla mynt och få extra bollar.', 'Detta paket innehåller datafilerna som behövs för att spela Neverball.']], 'opal-prd': ['demon för återställningsdiagnostik av OPAL-processorer', ['Detta paket tillhandahåller en demon för att läsa in och köra OpenPower-firmwarets binärfil för återställningsdiagnostik av processorer. Den ansvarar för underhåll av Power-maskinvara under drift.']], 'r-cran-mockr': ['simulera funktioner i GNU R vid testning', ["Tillhandahåller ett sätt att simulera en paketfunktion, det vill säga tillfälligt ersätta den för testning. Det är utformat som en direkt ersättning för 'testthat::with_mock()', som kan sluta fungera i R 3.4.0 och senare."]], 'tango-common': ['gemensamma filer för TANGO:s distribuerade styrsystem', ['Detta paket tillhandahåller gemensamma filer för det distribuerade styrsystemet TANGO och konfigurerar den nödvändiga infrastrukturen. För närvarande är det ett tomt paket.']]}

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
