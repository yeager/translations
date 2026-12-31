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
EXPECTED_SOURCE = {'cpp-16-aarch64-linux-gnu': '7c238da851fe526e10ee2b77af07ffb583618fd70a2b99d9ac0a8d7d99daf467', 'gpsd-clients': 'a3e920287ea1fb1df754ac4372f5537fddb51a16cd4860dcf491092060e8875d', 'python3-fixtures': '7aa688a2b4d790eead729427f58622d435cffb0230963055125baebed0a367c1', 'libpython3-dbg': '41e66f86c788f4e35bb092d59e448d98ed0ea80175e6ca32e0c56663afefb74f', 'python3-os-client-config': '779a543c2a5d3841f6431cf247db3a2bc1e654b36dec5068b842073270074623', 'postgis': '9b6753b7857dab0daa55e2b77a97de18061a446d912bc68c2d03463e2969a010', 'fonts-khmeros': '4381d84f3b167b1af9abe3118a46a42756164a0e721682129bb75068a4b1de20', 'libgvplugin-neato-layout8': 'a35976207cbed133462f11bca6f94a1836d85cf5a6c86a2d547b1ea84648f624', 'libkseexpr4': 'ac917eadfc8454a4f66ee7b41b797142c14a37bc7fc64e0b39c23ad86eb026e2'}  # gitleaks:allow - public source SHA256
TEXT = {'cpp-16-aarch64-linux-gnu': ('GNU C-förprocessor för aarch64-linux-gnu', ['En makroprocessor som GNU:s C-kompilator använder automatiskt för att omvandla program före själva kompileringen.', 'Detta paket har skilts ut från gcc för dem som behöver en förprocessor konfigurerad för arkitekturen aarch64-linux-gnu men inte kompilatorn.']), 'gpsd-clients': ('GPS – klienter', ['Tjänstedemonen gpsd kan övervaka en eller flera GPS-enheter som är anslutna till en värddator och göra alla data om sensorernas position och rörelser tillgängliga för frågor på port 2947.', 'Detta paket innehåller hjälpverktyg och exempelklienter för övervakning, testning, latensprofilering, enhetskonfiguration och simulering av gpsd.']), 'python3-fixtures': ('utökning av PyUnit för testfixturer utanför testfall – Python 3.x', ['En utökning av PyUnit för att definiera testfixturer utanför testfall. Varje fixtur kapslar in skapande, återanvändning och frigöring av ett tillstånd, exempelvis en tillfällig katalog på disken, en SQL-serveranslutning eller en viss objektgraf. Detta är mycket användbart för testning och allmän resurshantering.', 'Fixtures innehåller en basklass, koppling till unittest och ett antal färdiga konkreta fixturer.', 'Detta paket tillhandahåller Python 3.x-modulen.']), 'libpython3-dbg': ('Python 3-tolk med felsökningsstöd (version 3.14)', ['Python 3-tolk konfigurerad med --pydebug. Dynamiskt inlästa moduler söks först i /usr/lib/python3.14/lib-dynload/debug.']), 'python3-os-client-config': ('konfigurationsbibliotek för OpenStack-klienter – Python 3.x', ['os-client-config är ett bibliotek som samlar in klientkonfiguration för användning av OpenStack-moln på ett enhetligt och heltäckande sätt. Det kan hitta konfiguration för såväl ett enda moln som så många moln som anges i en konfigurationsfil. Det läser miljövariabler och konfigurationsfiler och innehåller även vissa leverantörsspecifika standardvärden så att extra information inte behövs för att använda OpenStack.', 'os-client-config tar hänsyn till alla vanliga OS_*-variabler. Det erbjuder inte bakåtkompatibilitet med tjänstespecifika variabler som NOVA_USERNAME.', 'Om miljövariabler finns men inga konfigurationsfiler skapar os-client-config ett molnkonfigurationsobjekt med namnet "openstack" som innehåller värdena från miljön.', 'Detta paket innehåller Python 3.x-modulen.']), 'postgis': ('stöd för geografiska objekt i PostgreSQL', ['PostGIS lägger till stöd för geografiska objekt i den objektrelationella databasen PostgreSQL. PostGIS ger i praktiken PostgreSQL-servern rumsliga funktioner så att den kan användas som bakgrundsdatabas för geografiska informationssystem (GIS), ungefär som ESRI:s SDE eller Oracles Spatial-tillägg. PostGIS följer OpenGIS-specifikationen "Simple Features Specification for SQL".', 'Detta paket innehåller PostGIS-program för användarrymden som importerar och exporterar form- och rasterfiler, nämligen pgsql2shp, raster2pgsql och shp2pgsql.']), 'fonts-khmeros': ('KhmerOS Unicode-typsnitt för khmer i Kambodja', ['Fria typsnitt för språket khmer som används i Kambodja, utvecklade av Khmer Software Initiative, en del av Open Forum of Cambodia.', 'Detta paket innehåller standardtypsnitt, dekorativa typsnitt, skärmtypsnitt och andra typsnitt.']), 'libgvplugin-neato-layout8': ('verktyg för grafritning – insticksmodulen neato_layout', ['Graphviz är en samling verktyg för att rita grafer. Se beskrivningen av paketet graphviz för en fullständig beskrivning.', 'Detta paket innehåller insticksmodulen neato_layout.']), 'libkseexpr4': ('inbäddningsbar motor för uttrycksutvärdering – delat bibliotek', ['SeExpr är ett inbäddningsbart språk för aritmetiska uttryck som ger flexibel konstnärlig kontroll och anpassning vid skapande av datorgrafik. Exempel på användningsområden är procedurell geometrigenerering, bildsyntes, simuleringsstyrning, folksamlingar och geometrisk deformering.', 'KSeExpr är en avknoppning av SeExpr som främst används för Krita.', 'Detta paket innehåller det delade kärnbiblioteket.'])}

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
