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
EXPECTED_SOURCE = {'slurm-wlm-basic-plugins': 'e5699008beb6fdd5b6e27f37f7c66d3483ae265a2f433e5806975d84817b883e', 'lua-sec': '028f33207c94a4e7f1fd4499fc39b2977204e015c6937fccf5b52bf8c7f0609d', 'ceph-mon': '691935e71ddaa47542b283c993461ecec4bb90e5fc093d48cb8c71f66aa524e8', 'qemu-system-sparc': '4459b25519f11087598e79aea2efdf08ad6762a9469f95dcd1055ac71a21b078', 'wimtools': '0eac6451e8b5f15c2cf1ddd589d6fc8bf55dcd6c3c2f88f5363658db963c4aa1', 'falkon': '0e5d1885fe6fb0a2e60016bcf60e6a81aa0fc687c0e42c5ba539fb8de93ab044', 'libkpim6gapicalendar6': '7a505b1f791829227c08556288ef2285c37cebf6cf047ef4482b3f1407ecb3b8', 'libkpim6gapipeople6': '4773a35aa8ee6d3f6ab68d5d3e7e1eb5b4b6f0c51fde0715a942185faa4f1c55', 'libkpim6gapitasks6': '699ef7dff3a578d444766d0a17dd3de2be21edee56c1f9bb4f27d3372a99bb1e', 'python3-pyppmd': 'e49064a596111767ec78efb01f9df6680690d260be7d4fae5cf67d99ce5f3eb2', 'libpython3-all-dev': '5dd435883a8e9c8046b90dbc678269b46ba4403468091c0a1ba604351f5457a2', 'python3-all-dev': 'a0f335be266cfc6b1776b78010797889017c5addf39a584ed54a918ff0cdb371', 'node-string-width': 'fff1bd367ce2f0977b1a41a3d25eac1f746dfe9bbdca6f8b3c313667b8acf1ee', 'libibus-1.0-dev': 'a1587a96ed7456e1431c2adca74ce158630478d5bfb9668119348a8548e18b6e', 'kdegames-card-data': 'e1d15d6de478933d1d594468a66488c3906d1ec6fe7be95b67eddda771f05f05', 'claws-mail': '1a51ffe6d854a33c39c989d99c67b75ade63ae1b58d4fc8527318b82d0dea09c', 'python3-rfc3986': '9a7ba566410d0ed63d0839783630ba3f3fdfdf421e9feec93118eaf16f52e7f8'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'slurm-wlm-basic-plugins': ['Grundinsticksmoduler för Slurm', ['Slurm Workload Manager är ett öppet system för hantering av klusterresurser och schemaläggning av jobb som strävar efter att vara enkelt, skalbart, portabelt, feltolerant och oberoende av sammankopplingsteknik. Detta paket innehåller Slurms grundinsticksmoduler.']], 'lua-sec': ['Bibliotek för SSL-socklar för Lua', ['Detta paket innehåller biblioteket luasec, som lägger till SSL-stöd ovanpå luasocket-biblioteket.']], 'ceph-mon': ['Övervakningsserver för lagringssystemet Ceph', ['Ceph är ett mycket skalbart, distribuerat lagringssystem med öppen källkod som körs på standardmaskinvara och tillhandahåller objekt-, block- och filsystemslagring.', 'Detta paket innehåller demonen för klusterövervakning i lagringssystemet Ceph. En eller flera instanser av ceph-mon bildar ett Paxos-kluster som fungerar som ett deltidsparlament och ger mycket tillförlitlig och beständig lagring av klustermedlemskap, konfiguration och tillstånd.']], 'qemu-system-sparc': ['Binärfiler för fullständig systememulering med QEMU (SPARC)', ['QEMU är en snabb processoremulator. Detta paket stöder för närvarande SPARC-emulering. Genom att använda dynamisk översättning uppnår det rimlig hastighet samtidigt som det är lätt att porta till nya värdprocessorer.', 'Detta paket tillhandahåller binärfiler för fullständig systememulering av följande SPARC-maskinvara: sparc och sparc64.', 'I systememuleringsläget emulerar QEMU ett helt system, inklusive en processor och olika kringkomponenter. Det underlättar testning och felsökning av systemkod. Det kan också användas för att tillhandahålla virtuell värdtjänst för flera virtuella maskiner på en enda server.']], 'wimtools': ['Verktyg för hantering av Windows Imaging-filer', ['WIM är ett arkivformat främst avsett för arkivering av Windows-filsystem. Det lagrar identiska data endast en gång och använder LZ77-baserad komprimering. Microsoft använder det för att distribuera och driftsätta Windows Vista och senare versioner.', 'Detta paket innehåller en fri implementation av verktyget ImageX som används för att skapa WIM-filer i Windows.']], 'falkon': ['Lättviktig webbläsare baserad på Qt WebEngine', ['Falkon är en ny och mycket snabb webbläsare med Qt WebEngine. Målet är att vara en lättviktig webbläsare som finns på alla större plattformar.', 'Falkon har alla standardfunktioner man förväntar sig av en webbläsare. Den innehåller bokmärken, historik (båda även i sidofältet) och flikar. Dessutom kan du hantera RSS-flöden med den medföljande RSS-läsaren, blockera annonser med den inbyggda AdBlock-modulen, blockera Flash-innehåll med Click2Flash och redigera den lokala databasen över CA-certifikat med SSL-hanteraren.']], 'libkpim6gapicalendar6': ['Bibliotek för integrering med Google Calendars tjänste-API', ['Detta paket ingår i libkgapi.']], 'libkpim6gapipeople6': ['Bibliotek för integrering med Google Peoples tjänste-API', ['Detta paket ingår i libkgapi.']], 'libkpim6gapitasks6': ['Bibliotek för integrering med Google Tasks tjänste-API', ['Detta paket ingår i libkgapi.']], 'python3-pyppmd': ['PPM-komprimeringsalgoritm (Prediction by Partial Matching) för Python', ['Modulen pyppmd tillhandahåller klasser och funktioner för att komprimera och dekomprimera textdata med komprimeringsalgoritmen PPM (Prediction by Partial Matching), som har flera implementationer. PPMd är Dmitry Shkarins implementation. PyPPMD använder Igor Pavlovs intervallkodare som introducerades i 7-zip.']], 'libpython3-all-dev': ['Paket som är beroende av alla Python 3-utvecklingspaket som stöds', ['Paketet är för närvarande beroende av libpython3.14-dev och libpython3.15-dev.', 'Detta är ett beroendepaket som används som byggberoende av andra paket för att undvika hårdkodade beroenden av specifika Python 3-utvecklingspaket.']], 'python3-all-dev': ['Paket som är beroende av alla Python 3-utvecklingspaket som stöds', ['Paketet är för närvarande beroende av python3.14-dev och python3.15-dev.', 'Detta är ett beroendepaket som används som byggberoende av andra paket för att undvika hårdkodade beroenden av specifika Python 3-utvecklingspaket.']], 'node-string-width': ['Hämta den visuella bredden på en sträng', ['Vissa Unicode-tecken använder mer eller mindre än normal bredd när de skrivs ut på kommandoraden.', 'Denna Node.js-modul hämtar en strängs visuella bredd, alltså det faktiska antalet kolumner som krävs för att visa den.', 'Node.js är en händelsebaserad JavaScript-motor för serversidan.']], 'libibus-1.0-dev': ['Intelligent Input Bus – utvecklingsfiler', ['IBus är ett intelligent inmatningsramverk för Linux. Det tillhandahåller ett fullfjädrat och användarvänligt gränssnitt för inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt utveckla inmatningsmetoder.', 'Detta paket innehåller de headerfiler och statiska bibliotek som behövs för att utveckla IBus-program.']], 'kdegames-card-data': ['Kortlekar för KDE-spel', ['Detta paket innehåller en samling kortteman för KDE:s kortspel.', 'Detta paket ingår i KDE:s spelmodul.']], 'claws-mail': ['Snabb, lättviktig och användarvänlig GTK-baserad e-postklient', ['Claws Mail är en kraftfull och fullfjädrad e-postklient som tidigare hette Sylpheed-Claws. Den kan också utökas med inläsningsbara insticksmoduler som ger stöd för ytterligare funktioner, såsom andra lagringsformat, flödesläsning, kalenderhantering och e-postfiltrering.']], 'python3-rfc3986': ['Validering av URI-referenser enligt RFC 3986 – Python 3.x', ['Detta paket tillhandahåller en Python-implementation av RFC 3986, inklusive validering och tolkning av auktoritetsdelen.', 'Detta paket innehåller modulen för Python 3.x.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
