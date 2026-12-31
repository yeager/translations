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
EXPECTED_SOURCE = {'libjs-jquery-timepicker': 'bcfbad2ca8e9f0c1baa625f6870786924e6e05bf4483bc158d350a0f41b0aa58', 'python3-apsw': 'a5b02209878072770fe3d49aeabce1d54a206130222b01b40431f05f91b1d87f', 'python3-pure-eval': 'd4cac58a3273b082f5359cc54b8e66cb8d3296962e423faaf6c5abdb2c833d98', 'libyubikey-udev': '47e54152624be3916167c4812742d964dafd20d860d2608eb69cbdcdfdc245b8', 'libdbd-pg-perl': '958b8faf306be618c542031db901af36e8d070225c8796c37baa7a9f46d715c7', 'golang-src': '194c7f9f66697c66d5f801e5e9cbf3972a2dbcb36475ef1eca342f5cc9a4cd3e', 'fonts-wqy-zenhei': '95754449bf7d53a311af6282b39300666b03b2263b3a78e6e3f7f68383abda81', 'gnote': '0dd940f9c4cf425537c915556916d3f02065d6dbd02c92daf7bdb84d420f9f02', 'libwebsockets19t64': '0ae1f220865ceac3791740f61d3e55b858e95ffee9d4737a437a5f831085937a', 'libldap-dev': '90f849f8418458410b9400a94111b0a99e3c3ec05a795112d1d966f50d1a335e', 'php-twig': 'fd8ff571bf9d1371166e40333ccd8d8432f2c5625c3f7c610c82b3f41095ee62', 'fonts-tlwg-loma-otf': '59079f37a7d9630656c148f6dd6e467fc575f5b412a5fa23e272968c21b7d9d5', 'picom': '8cc5e750d189ed0430f733d7e8628f9cc39a18933ad6a9c9fc5ac8688a9b7b5d', 'python3-aiodns': 'f071640a3322cace3d10c310730944bd8bbe64809e00cce4bb2de3b856043dc9', 'llvm-21-runtime': 'ebd8a5009915198b409c59f367f80f75672c184f21c27d4a42e717485fbb7832'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libjs-jquery-timepicker': ['Tillägg för tidsval i jQuery UI datepicker', ['Webbsidor som bara använder jQuery UI datepicker kan välja tidsstämplar med en upplösning på en dag. Med detta tillägg för tidsval kan användaren ange tidsstämplar med en upplösning på en minut.']], 'python3-apsw': ['Ytterligare ett Python-gränssnitt till SQLite 3 (Python 3)', ['APSW (Another Python SQLite Wrapper) är ett SQLite 3-gränssnitt som ger ett så tunt lager som möjligt ovanpå SQLite 3. Allt du kan göra från SQLite 3:s C-API kan du göra från Python. Även om APSW:s API påminner något om Pythons DB-API följer det inte den specifikationen utan fungerar i stället som SQLite 3.', 'Detta paket innehåller tillägget byggt för Python 3.']], 'python3-pure-eval': ['Utvärdera Python-AST-noder säkert utan sidoeffekter', ['Python-bibliotek för att utvärdera vissa AST-noder utan att utlösa godtycklig kod som kan ha oönskade sidoeffekter.']], 'libyubikey-udev': ['udev-regler för åtkomst till YubiKeys utan särskilda rättigheter', ['YubiKeys är USB-token som fungerar som tangentbord och genererar engångslösenord eller statiska lösenord.', 'Detta paket innehåller udev-reglerna som gör det möjligt för användare utan särskilda rättigheter att använda YubiKey-enheter.']], 'libdbd-pg-perl': ['Perl DBI-drivrutin för databasservern PostgreSQL', ['DBD::Pg är en databasdrivrutinsmodul för Perl DBI som arbetar med DBI-modulen för att ge åtkomst till PostgreSQL-databaser. Den gör det möjligt att styra en PostgreSQL-databas i ett Perl-skript.']], 'golang-src': ['Programspråket Go – källfiler', ['Programspråket Go är ett projekt med öppen källkod som ska göra programmerare mer produktiva. Go är uttrycksfullt, koncist, rent och effektivt. Dess samtidighetsmekanismer gör det enkelt att skriva program som utnyttjar flerkärniga och nätverksanslutna maskiner, medan dess nya typsystem möjliggör flexibel och modulär programkonstruktion. Go kompilerar snabbt till maskinkod men har samtidigt bekvämligheter som skräpsamling och kraftfull dynamisk reflektion. Det är ett snabbt, statiskt typat, kompilerat språk som känns som ett dynamiskt typat, tolkat språk.', 'Detta är ett beroendepaket som beror på standardkällkoden för Go:s standardbibliotek, vilken behövs för att bygga med go.']], 'fonts-wqy-zenhei': ['”WenQuanYi Zen Hei” – kinesiskt typsnitt i Hei-Ti-stil (utan seriffer)', ['WenQuanYi Zen Hei är ett kinesiskt typsnitt i Hei-Ti-stil (utan seriffer). Det utformades för allmän textformatering och visning av kinesiska tecken och tecken från många andra språk på skärmen. De förtjockade strecken i glyferna ger bättre skärmkontrast och gör dem lättare att läsa och känna igen. De inbäddade bitmappsglyferna förbättrar skärmvisningen ytterligare och kan aktiveras med de medföljande konfigurationsfilerna.', 'WenQuanYi Zen Hei täcker en stor del av de kinesiska Hanzi-glyferna, inklusive både förenklade och traditionella former. Typsnittet har över 35 000 glyfer, däribland över 21 000 kinesiska Hanzi. Det täcker hela teckenuppsättningen GBK (CP936), CJK Unified Ideographs samt de kodpunkter som behövs för språkmiljöerna zh_CN, zh_SG, zh_TW, zh_HK, zh_MO, ja (japanska) och ko (koreanska) i fontconfig.', 'Från och med version 0.8 tillhandahåller detta typsnittspaket två familjer, det proportionella ”WenQuanYi Zen Hei” och det fastbreddade typsnittet ”WenQuanYi Zen Hei Mono”.']], 'gnote': ['Anteckningsprogram för skrivbordet med Wikilänkar', ['Gnote är ett enkelt och lättanvänt anteckningsprogram för skrivbordet. Det låter dig organisera anteckningarna på ett smart sätt genom att enkelt länka samman idéer med länkar av Wiki-typ.', 'Det är en portning av Tomboy till C++ och använder mindre resurser.']], 'libwebsockets19t64': ['Lättviktigt C-bibliotek för WebSocket', ['Libwebsockets är ett lättviktigt bibliotek helt i C för både WebSocket-klienter och servrar. Det har utformats för att använda minimalt med processor- och minnesresurser och ge hög genomströmning i båda riktningarna.', 'Detta paket innehåller det huvudsakliga delade biblioteket.']], 'libldap-dev': ['Utvecklingsbibliotek för OpenLDAP', ['Detta paket gör det möjligt att utveckla LDAP-program med OpenLDAP-biblioteken. Det innehåller headerfiler, bibliotek och länkar för att möjliggöra statisk och dynamisk länkning.']], 'php-twig': ['Flexibel, snabb och säker mallmotor för PHP', ['Twig är en snabb, säker och flexibel mallmotor för PHP som implementerar ett eget domänspecifikt språk med ursprung i mallarna Jinja och Django.']], 'fonts-tlwg-loma-otf': ['Thailändskt OpenType-typsnitt Loma', ['Detta paket tillhandahåller det thailändska typsnittet Loma UI från NECTEC i OpenType-format.', 'Typsnittet tillhandahåller thailändska glyfer kompatibla med Arial med mått optimerade för användargränssnitt på skärmen. Exempelvis är radavståndet mindre än i vanliga typografiska utformningar, så att fler rader kan visas på skärmen.']], 'picom': ['Lättviktig kompositionshanterare för X11', ['picom är en kompositionshanterare för X11 baserad på xcompmgr. Utöver skuggor, toning och genomskinlighet implementerar picom styrning av fönsterramars opacitet, genomskinlighet för inaktiva fönster och skuggor på argb-fönster.', 'picom är en förgrening av compton, som verkar ha slutat underhållas.']], 'python3-aiodns': ['Asynkront bibliotek för DNS-uppslagning', ['Modulen aiodns implementerar en icke-blockerande DNS-uppslagare anpassad för Pythons asyncio-miljö. Den omsluter det snabba DNS-biblioteket c-ares (via pycares) och tillhandahåller ett tydligt, korutinvänligt API så att Python-program kan göra DNS-uppslagningar utan att blockera händelseslingan. Biblioteket stöder alla typer av DNS-frågor (A, AAAA, CNAME, MX, TXT osv.) och tillhandahåller även hjälpfunktioner för namn- och adressuppslagning samt omvända uppslagningar.']], 'llvm-21-runtime': ['Modulär kompilator- och verktygskedjeteknik, IR-tolk', ['LLVM är en samling bibliotek och verktyg som gör det enkelt att bygga kompilatorer, optimerare, kodgeneratorer för just-in-time-körning och många andra kompilatorrelaterade program.', 'LLVM använder en enda språkoberoende virtuell instruktionsuppsättning både som kodrepresentation utanför körningen (för att kommunicera kod mellan kompilatorfaser och till körningssystem) och som kompilatorns interna representation (för att analysera och omvandla program). Denna beständiga kodrepresentation gör att en gemensam uppsättning avancerade kompilatortekniker kan tillämpas vid kompilering, länkning, körning eller under inaktiva perioder mellan körningar.', 'Detta paket tillhandahåller det minimum som krävs för att köra program i LLVM-format.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
