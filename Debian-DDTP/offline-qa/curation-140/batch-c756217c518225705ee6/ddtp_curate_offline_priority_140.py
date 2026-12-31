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
EXPECTED_SOURCE = {'libvulkan-dev': 'c314eab883ab9ce0297b6b8870d5b27aa53ec6906ea862056df76bea4abaae6f', 'gyp': 'e491689067b8908097aa7aeec1bb7a9efb77c40ac94582b2bd8aaf544829d37a', 'fonts-roboto-slab': 'fc692a63f1b245bb3cbb3fef660ea8d4d61e7e5104e90b3386c8c02d63e1f623', 'qml6-module-org-kde-kirigamiaddons-private': '6bece64463286b86f946556380c1d1bfb9f59d80d9116ea770f5e6577e82ed7b', 'kmag': 'acab8b663bda821f2327e2b867625c7dc104fa9d0c4c139fb31c034e3f3ad8d5', 'python3-hpack': '4f06518995014c0a06fe3291675524e68c6916dfdd4c5633c045879c30533712', 'libgeoip1t64': '00e5f2f750c4f8e9d62a3eff4aeee6553bd1e061c61b54fca3ea32fe7bde769d', 'kmousetool': '0bb3dd6a027ef589ed7dfc0c31a66a535eb512732cc3671ee71c64cba5b30dc6', 'libegl-dev': 'c95a7de6b1ce805fd219eef6ef25ebcb430f51df58a7915ba812ce49f579482d', 'python3-h2': '327bcce2690bd3a17154ef37b61914b2a428b5de2d8415f5b3999121b18f1a52', 'python3-pytz': '9f60c6fa444dd4ce8d4b2d495ff3f672aab8466a1af346acc2eb7bb6209dd2ec', 'libfm-gtk-data': 'c840c2dee665e761452869df471ccb78f0c4dd7c8570885bf12a4e36480be6c7', 'libfm-gtk3-4t64': 'cc91aaab8451c99d3246e357abd4e42544dbbc0bde9e7a35667ca33ee6ffc57a', 'libgvc7': '33696aaff85db43573c2a751728eb04c865af6b169411689b7078063b36bb52c', 'thunderbird-l10n-de': '204d3273ad2ce25b539f19015668aed3e6abb2036047736ab0b3b805acfff9c7'}  # gitleaks:allow - public source SHA256
TEXT = {'libvulkan-dev': ['Vulkan-laddarbibliotek – utvecklingsfiler', ['Laddaren implementerar huvudbiblioteket för VK. Den hanterar lager och drivrutiner. Laddaren stöder fullt ut användning av flera GPU:er. Som en del av detta skickar den API-anrop till rätt drivrutin och rätt lager utifrån det GPU-objekt som programmet valt.', 'Detta paket innehåller filer för utveckling.']], 'gyp': ['plattformsoberoende generator för byggskript', ['GYP (Generate Your Projects) är ett verktyg som genererar inbyggda byggfiler för Visual Studio, Xcode, SCons och make från en projektbeskrivning i ett enkelt format inspirerat av JSON. Syntaxen är en universell plattformsoberoende byggrepresentation som ändå tillåter tillräcklig plattformsspecifik flexibilitet för att hantera skillnader som inte går att förena.']], 'fonts-roboto-slab': ['Googles typsnittsfamilj Roboto (antikva med kraftiga seriffer)', ['Roboto är Googles signaturfamilj av typsnitt, standardtypsnittet i Android och ChromeOS och det rekommenderade typsnittet för Googles visuella språk Material Design.', 'Roboto stöder alla latinska, kyrilliska och grekiska tecken i Unicode 7.0 samt valutasymbolen för georgisk lari, som ska publiceras i Unicode 8.0.', 'Detta paket innehåller Slab Serif-typsnittet i typsnittsfamiljen Roboto.']], 'qml6-module-org-kde-kirigamiaddons-private': ['privat hjälpmodul i QML för kirigami-addons', ['Detta paket innehåller den privata QML-modulen för kirigami-addons. Modulen är inte avsedd att användas av andra moduler än kirigami-addons.']], 'kmag': ['skärmförstorare för KDE', ['KMag är KDE:s verktyg för att förstora skärmen.', 'Du kan använda KMagnifier för att förstora en del av skärmen, ungefär som ett förstoringsglas förstorar liten tryckt text eller ett fotografi. Programmet är användbart för många slags användare, från forskare, konstnärer och webbformgivare till personer med nedsatt syn.', 'Detta paket ingår i KDE:s tillgänglighetsmodul.']], 'python3-hpack': ['HTTP/2-huvudkodning (HPACK) helt i Python 3', ['Denna modul innehåller logik för kodning av HTTP/2-huvuden (HPACK) helt skriven i Python, för användning i Python-program som implementerar HTTP/2. Den innehåller också ett kompatibilitetslager som automatiskt aktiverar användning av nghttp2 om det är tillgängligt.', 'Detta är versionen för Python 3 av paketet.']], 'libgeoip1t64': ['IP-till-land-uppslagning utan DNS (bibliotek)', ['GeoIP är ett C-bibliotek som gör det möjligt att hitta vilket land en IP-adress eller ett värdnamn kommer från. Det använder en filbaserad databas.', 'Databasen innehåller helt enkelt IP-block som nycklar och länder som värden och bör vara mer fullständig och korrekt än uppslagningar med omvänd DNS.', 'Detta paket innehåller det delade biblioteket.']], 'kmousetool': ['verktyg för mushantering för personer med funktionsnedsättning', ['KMouseTool klickar med musen när muspekaren stannar upp en kort stund. Det utformades för att hjälpa personer med belastningsskador som får ont av att trycka på knappar.', 'Detta paket ingår i KDE:s tillgänglighetsmodul.']], 'libegl-dev': ['leverantörsneutralt bibliotek för GL-anrop – utvecklingsfiler', ['Detta är en implementation av det leverantörsneutrala fördelningslagret som hanterar OpenGL API-anrop mellan flera leverantörer bildskärmsvis för varje skärm.', 'Detta paket tillhandahåller utvecklingsmiljön för att kompilera program mot EGL-biblioteket.']], 'python3-h2': ['HTTP/2-protokollstack som tillståndsmaskin helt i Python 3', ['Denna modul innehåller en HTTP/2-protokollstack helt skriven i Python. Den har utformats från grunden för att kunna bäddas in i valfritt program och säkerställa att du kan använda HTTP/2 oavsett programmeringsparadigm.', 'Detta är versionen för Python 3 av paketet.']], 'python3-pytz': ['Olsons tidszonsdatabas för Python 3', ['python3-pytz tillhandahåller Olsons tidszonsdatabas i Python. Biblioteket möjliggör noggranna och plattformsoberoende tidszonsberäkningar med Python. Det löser också problemet med tvetydiga tider när sommartiden upphör. Mer om detta finns i Pythons biblioteksreferens (datetime.tzinfo).', 'Detta paket innehåller versionen för Python 3.']], 'libfm-gtk-data': ['filhanteringsstöd (gemensamma data för GTK+-biblioteket)', ['LibFM tillhandahåller filhanteringsfunktioner byggda ovanpå Glib/GIO och ger ett praktiskt API på högre nivå.', 'Detta paket innehåller gemensamma data för GTK+-biblioteket.']], 'libfm-gtk3-4t64': ['filhanteringsstöd (GTK+ 3.0-gränssnittsbibliotek)', ['LibFM tillhandahåller filhanteringsfunktioner byggda ovanpå Glib/GIO och ger ett praktiskt API på högre nivå.', 'Detta paket innehåller GTK+-gränssnittet för version 3.0.']], 'libgvc7': ['verktyg för grafritning – gvc-bibliotek', ['Graphviz är en samling verktyg för att rita grafer. Se beskrivningen av paketet graphviz för en fullständig beskrivning.', 'Detta paket innehåller gvc-biblioteket.']], 'thunderbird-l10n-de': ['tyskt språkpaket för Thunderbird', ['Thunderbird är en e-postklient som lämpar sig för fri distribution. Målet med Thunderbird är att skapa ett plattformsoberoende, fristående e-postprogram med gränssnittsbeskrivningsspråket XUL.', 'Detta paket innehåller den tyska lokaliseringen av Thunderbird.']]}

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
