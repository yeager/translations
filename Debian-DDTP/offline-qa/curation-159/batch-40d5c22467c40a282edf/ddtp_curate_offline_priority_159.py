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
EXPECTED_SOURCE = {'libimecore0': 'f8d9a0bb9cf2ebc9bf1fc11a7f29c8cd8dcab3119604164dba0bddbef960a831', 'isympy3': 'a56e579a3ee80cde9db2c5bed664d977a7fc4011305f4a28f2d9e2876922d3e9', 'freetds-common': 'db3803e1b8d496e4f2795bdbb2f8595748fbf26f1d7bf438f819cf6533e84d54', 'python3-nbformat': '6e32e1fa1aca9850706629f857a751486e0bfdd95b2433d11347b6567dc22196', 'python3-werkzeug': '53c8cb1bf75ef5a1e196b811ace25d0191e76963754804f6c2d4336293a763bd', 'firefox-esr-l10n-it': 'aae60cb2f0bfc6b88be62c77357008f39391b7862bdab41867871c049ab86c30', 'php-intl': 'fa188ebcee7663ed48837a04196d3bca07c6f947f59ac07378924b2671df91b2', 'mesa-va-drivers': 'e5a688f76e9ec94fe66ab13cdd8f16ed268181d3190d8644357bfe6f059139c7', 'python3-qrcode': 'bb606863a8a56085e4de9e7d565abaf4e9bb96823e72323f000619129992b1d3', 'alacritty': '097252277dbec4f4ab06a6e5e1e337a8c12ef4eee34e82b6f7becd2566a773b0', 'libytnef0': '9c5bf77ba698908f2cc7dcfbf2baf84c49cb3a055f5d011494e08292916fe577', 'lxqt-config': '50d405330c731fb14d800d42a23ee6e02e2d3f3736071a4e171dcddad581366f', 'libdialog15': '8a5276be1c36faac983c200943207335ff1a88e42e708eb09be7b48c48bb9b4a', 'libwmf-0.2-7': '8306f549b90fadfc952b1e91365b96d89abecbd0214a9ff30dfd42793411f524', 'libiio0': 'befe5ff56a18e980d06152fe64bdd17a25c554764efb4352c2d50a80d2cca615', 'python3-cffi': 'f5e7647f0128daf09e232ac84d87ea8b13b337e73686e345718a9af0a88e7a0d'}  # gitleaks:allow - public source SHA256
TEXT = {'libimecore0': ['Allmän implementation av inmatningsmetoder (kärnbibliotek)', ['Libime är ett allmänt bibliotek för implementation av inmatningsmetoder. Det används främst av fcitx5, nästa generation av ramverket för inmatningsmetoder fcitx.', 'Detta paket tillhandahåller dess kärnbibliotek.']], 'isympy3': ['Python 3-skal för SymPy', ['SymPy är ett Python-bibliotek för symbolisk matematik. Målet är att bli ett fullfjädrat datoralgebrasystem (CAS) samtidigt som koden hålls så enkel som möjligt för att vara begriplig och lätt att utöka. SymPy är helt skrivet i Python och kräver inga externa bibliotek, förutom eventuellt stöd för plottning.', 'Detta paket innehåller ett skal för Python 3, ett IPython-skal om du har paketet ipython3 installerat, som omsluter SymPy.']], 'freetds-common': ['Konfigurationsfiler för FreeTDS SQL-klientbibliotek', ['FreeTDS är en implementation av protokollet Tabular DataStream som används för anslutning till MS SQL- och Sybase-servrar via TCP/IP.', 'Detta paket hanterar konfigurationsfilerna som är gemensamma för alla implementationer av TDS-klientbiblioteken (CT-Lib, DB-Lib och ODBC) och som lagras i /etc/freetds/.']], 'python3-nbformat': ['Jupyter-anteckningsboksformat (Python 3)', ['Denna programvarukomponent innehåller referensimplementationen av Jupyters anteckningsboksformat och Python-API:er för att arbeta med anteckningsböcker.', 'Detta paket installerar biblioteket för Python 3.']], 'python3-werkzeug': ['Samling verktyg för WSGI-program (Python 3.x)', ['Web Server Gateway Interface (WSGI) är en standard för gränssnittet mellan webbserverprogramvara och webbapplikationer skrivna i Python.', 'Werkzeug är ett lättviktigt bibliotek för att använda WSGI. Det har objekt för förfrågningar och svar, ett interaktivt felsökningssystem och en kraftfull URI-dirigerare. Kombinera det med valfria tredjepartsbibliotek och mellanprogram för att enkelt skapa ett eget applikationsramverk.', 'Detta paket innehåller modulen för Python 3.x.']], 'firefox-esr-l10n-it': ['Språkpaket på italienska för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller översättningen av Firefox ESR till italienska.']], 'php-intl': ['Internationaliseringsmodul för PHP [standardversion]', ['Detta paket tillhandahåller en internationaliseringsmodul för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.', 'Detta är ett beroendepaket som beror på standardversionen av PHP, för närvarande 8.6.']], 'mesa-va-drivers': ['Mesa VA-API-grafikdrivrutiner – övergångspaket', ['Detta övergångspaket ser till att äldre versioner av mesa-va-drivers ersätts av mesa-libgallium vid uppgraderingar.', 'Detta är ett övergångspaket utan eget innehåll och kan tas bort utan risk.']], 'python3-qrcode': ['Bibliotek för att skapa QR-kodsbilder – Python 3.x', ['Detta paket tillhandahåller en modul för att skapa QR-koder helt i Python. Den använder Python Imaging Library (PIL) för att skapa QR-koder. Till skillnad från modulen python-qrencode behöver den inget ytterligare C-bibliotek.', 'Paketet tillhandahåller också ett kommandoradsverktyg för att skapa QR-koder och antingen skriva dem till en fil eller visa dem som ASCII-grafik i terminalen.', 'Detta paket tillhandahåller modulen för Python 3.x.']], 'alacritty': ['Snabb plattformsoberoende OpenGL-terminalemulator', ['Alacritty är en modern terminalemulator med lämpliga standardinställningar och omfattande konfigurationsmöjligheter. Genom att integreras med andra program i stället för att återimplementera deras funktioner erbjuder den flexibla funktioner med hög prestanda.', 'Installera paketet ncurses-term på fjärrsystem så att de känner igen Alacrittys värde för TERM.']], 'libytnef0': ['Förbättrad avkodare för application/ms-tnef-bilagor', ["Yerase's TNEF Stream Reader låter dig avkoda e-postbilagor av typen application/ms-tnef. De heter vanligen ”winmail.dat” och är ett filbehållarformat som i allmänhet bara kan läsas av Microsoft Outlook. Vissa TNEF-strömmar innehåller också RTF-formaterade data.", 'libytnef0 är stödbiblioteket som gör dessa funktioner tillgängliga för andra program. Programmet ytnef är gränssnittet till biblioteket, så du bör antagligen installera det (ingår i ytnef-tools) om du vill dra nytta av det.']], 'lxqt-config': ['Central för systeminställningar i LXQt', ['Centralen för systeminställningar i LXQt samlar alla konfigurationsverktyg samt motsvarande verktyg för andra LXQt-komponenter eller tredjepartsprogram.', 'Detta paket innehåller LXQt:s grafiska konfigurationsgränssnitt.']], 'libdialog15': ['Visar användarvänliga dialogrutor – delat bibliotek', ['Programmet dialog gör det möjligt att visa flera olika typer av dialogrutor från skalskript. Det gör att den som utvecklar ett skript kan kommunicera med användaren på ett mycket smidigare sätt.', 'Detta paket innehåller det delade biblioteket.']], 'libwmf-0.2-7': ['Bibliotek för konvertering av Windows-metafiler', ['Windows metafile (WMF) är ett bildformat som används av många Windows-program, till exempel Microsoft Word. libwmf är ett bibliotek för att tolka bilder i metafilsformat och antingen visa dem via X eller konvertera dem till standardformat som PNG, JPEG, PS, EPS och SVG(Z).', 'Detta paket innehåller det delade biblioteket.']], 'libiio0': ['Bibliotek för gränssnitt mot IIO-enheter', ['Libiio är ett bibliotek som utformats för att underlätta utvecklingen av program som kommunicerar med industriella in- och utenheter (IIO) via IIO-undersystemet i Linuxkärnan.', 'Detta paket innehåller det delade biblioteket.']], 'python3-cffi': ['Gränssnitt för anrop av C-kod från Python 3', ['Ett smidigt och tillförlitligt sätt att anropa C-kod från Python 3.', 'Projektets mål är att tillhandahålla ett smidigt och tillförlitligt sätt att anropa C-kod från Python. Det behåller Python-logiken i Python och minimerar mängden C-kod som behövs. Det kan arbeta på antingen C-API- eller ABI-nivå, till skillnad från de flesta andra metoder som bara stöder ABI-nivån.', 'Detta paket innehåller det bygg- och körningsstöd som behövs för cffi-moduler.']]}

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
