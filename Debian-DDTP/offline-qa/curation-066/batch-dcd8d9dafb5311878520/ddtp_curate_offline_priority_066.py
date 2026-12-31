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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'libkf5kiontlm5': 'c4e1b9e4e84ab58a399f7f571922e881fbd468bd910803e46fb974783a354251', 'libfakeroot': '8f091426b0f5a9a89dab8bc232bcd64141f483a19d5efb8b5dfc01aa1a938dc0', 'crun': 'a0aaf607d32c856f4cef6291846c4493049e02dabae6036af6e38cef64c277d3', 'default-jre-headless': 'd6409d00429e066b79c60aec6889c1206b5c2661c1d536c24de9b5479da645ad', 'fonts-vlgothic': '2558425926ec55ae1fd236293543d0cfa37f7679b797b25748c80a0c4e536a18', 'libboost-program-options1.92.0': '25e6e471cc9122ca0fab9cf34352a257bdc9517a56b8149e2e318c681e06e2a2', 'libraw25': '626a03cdf1f000313a260fff68d1e2927b48211ad0514a59e8d3b93e7654d30d', 'libboost-thread1.92.0': 'b4e65939b4c4ba00f6f79baffd7861f4be1cdd1b0de55167d495e435dfbf0ae9', 'libconfig++15': 'c363c9a551318d7d2175ab7651014defedc384f84a18559abeac5ec9d4837c02', 'ansible-core': '0bdc30a2637cf3f9583d2d28773c2b502cd7ecfa33242aa506a095fc4e5679af', 'libfmt12': '1389fe8a56f7b1e950d5878b842aa99da7b904197ac15a22b873466620024e91'}  # gitleaks:allow - public source SHA256 digests

# Exact English revision, and reviewed translations keyed by literal CTAN names.
EXPECTED_SOURCE = {'texlive-plain-generic': '3aeebb82e4643d29eb5d285838bb2dc0d2855117f5296cf46f70cd115868a027'}  # gitleaks:allow - public source SHA256
ENTRIES = {'abbr': 'Enkla makron för förkortningar i Plain TeX och LaTeX', 'abstyles': 'Anpassningsbara BibTeX-format', 'advice': 'Utöka kommandon och miljöer', 'apnum': 'Tal med godtycklig precision, implementerade med TeX-makron', 'autoaligne': 'Justera termer och led i matematiska uttryck', 'barr': 'Diagrammakron av Michael Barr', 'bitelist': 'Dela upp en lista under TeX:s tokenläsning', 'borceux': 'Diagrammakron av Francois Borceux', 'c-pascal': 'Sätt Python-, C- och Pascal-program', 'calcfrac': 'Beräkna värdet av ett uttryck med bråk', 'catcodes': 'Generell hantering av TeX:s kategorikoder', 'chronosys': 'Rita tidslinjediagram', 'collargs': 'Samla argument till valfritt kommando', 'colorsep': 'Färgseparering', 'comment2tex': 'Infoga kommenterade källfiler som LaTeX-listningar', 'compare': 'Jämför två strängar', 'crossrefenum': 'Smart sättning av numrerade korsreferenser för olika TeX-format', 'cweb-old': '', 'dinat': 'Bibliografistil för tyska texter', 'dirtree': 'Visa träd i stil med Windows Explorer', 'docbytex': 'Skapa dokumentation från källkod', 'dowith': 'Tillämpa ett kommando på en lista med objekt', 'eijkhout': 'Victor Eijkhouts paket', 'encxvlna': 'Infoga fasta blanksteg med encTeX', 'eoldef': 'Definiera kommandon som tar resten av källraden som argument', 'epigram': 'Visa korta citat', 'epsf': 'Enkla makron för EPS-inbäddning', 'epsf-dvipdfmx': 'Plain TeX-fil för att använda epsf.tex med (x)dvipdfmx', 'etoolbox-generic': 'Laddare för etoolbox.sty i andra format än LaTeX', 'expex-acro': 'Omslag för paketet expex', 'expkv-bundle': 'En expanderbar nyckel/värde-implementation med tillbehör', 'fenixpar': 'Engångsändringar av tokenregister som \\everypar', 'figflow': 'Låt text flöda runt en figur', 'fixpdfmag': 'Korrigera förstoringen i pdfTeX', 'fltpoint': 'Enkel flyttalsaritmetik', 'fntproof': 'Programmerbar generator för typsnittsprover', 'font-change': 'Makron för att byta text- och matematiktypsnitt i Plain TeX', 'fontch': 'Byt typsnitt, storlekar och kodningar i Plain TeX', 'fontname': 'System för att namnge typsnitt', 'gates': 'Stöd för modulär och anpassningsbar kod', 'getoptk': 'Definiera makron med avancerade alternativ', 'gfnotation': 'Sätt Gottlob Freges notation i Plain TeX', 'gobble': 'Fler makron för att sluka argument i Plain TeX och LaTeX', 'graphics-pln': 'Grafik i LaTeX-stil för användare av Plain TeX', 'gtl': 'Hantera generaliserade tokenlistor', 'hlist': 'Horisontella och spaltindelade listor', 'hyplain': 'Grundläggande stöd för flera språk i Plain TeX', 'ifis-macros': 'Kontrollera om en indatasträng är ett tal eller en dimension för TeX', 'inputnormalization': 'Omslag för XeTeX:s och LuaTeX:s indatanormalisering', 'insbox': 'Infoga bilder eller boxar i stycken', 'js-misc': 'Blandade makron av Joachim Schrod', 'kastrup': 'Omvandla tal till binär, oktal och hexadecimal form', 'lambda-lists': 'Listor i TeX:s tokenläsning', 'langcode': 'Enkla språkspecifika inställningar baserade på språkkoder', 'lecturer': 'Presentationer på skärmen för nästan alla format', 'letterspacing': 'Spärra bokstäver', 'librarian': 'Verktyg för att skapa bibliografier i TeX', 'listofitems': 'Hämta listobjekt med valfritt avgränsningstecken', 'localloc': 'Makron för lokal tilldelning av TeX-register', 'mathdots': 'Punktkommandon för matematik som tar hänsyn till typsnittsstorlek', 'measurebox': 'Noggranna mätningar av glyfer', 'metatex': 'Infoga Metafont-bilder i TeX-källkod', 'midnight': 'En uppsättning användbara makroverktyg', 'mkpattern': 'Verktyg för att skapa avstavningsmönster', 'mlawriter': 'Skriv dokument i MLA-stil med Plain TeX', 'modulus': 'Operator för rest och heltalskvot i TeX utan att ändra indata', 'multido': 'En slingfunktion för generell TeX', 'namedef': 'TeX-definitioner med namngivna parametrar', 'navigator': 'PDF-funktioner för olika format och motorer', 'newsletr': 'Makron för nyhetsbrev med Plain TeX', 'nth': 'Skapa engelska ordningstal', 'ofs': 'Makron för att hantera stora typsnittssamlingar', 'olsak-misc': 'Samling av Plain TeX-makron av Petr Olsak', 'outerhbox': 'Samla horisontellt material som ska ingå i ett stycke', 'path': 'Sätt banor som kan brytas', 'pdf-trans': 'En uppsättning makron för olika omvandlingar av TeX-boxar', 'pdfmsym': 'PDF-matematiksymboler, olika ritade matematiska symboler', 'pdftoolbox': 'Verktygslåda för att skapa vackra dokument med plain pdfTeX', 'pitex': 'Dokumentationsmakron', 'placeins-plain': 'Infogningar som stannar på sin plats', 'plain-grid': 'Fyra uppsättningar makron för sättning på ett baslinjerutnät', 'plain-widow': 'Tre utmatningsrutiner som utökar \\plainoutput', 'plainpkg': 'En minimal metod för att skapa generella paket', 'plipsum': 'Lorem ipsum för Plain TeX-utvecklare', 'plnfss': 'Typsnittsval för Plain TeX', 'plstmary': "Typsnittsstöd för St. Mary's Road i Plain TeX", 'poormanlog': 'Logaritmer och potenser med nästan 9 siffrors precision', 'present': 'Presentationer med Plain TeX', 'pwebmac': 'Samordnade WEB-makron för DVI- och PDF-utmatning', 'random': 'Generera slumptal i TeX', 'randomlist': 'Hantera databas, slingor och slumpval för personliga övningar', 'resumemac': 'Plain TeX-makron för meritförteckningar', 'ruler': 'En typografisk linjal för TeX', 'schemata': 'Skriv ut ämnesdiagram', 'shade': 'Skugga textstycken', 'simplekv': 'Ett enkelt nyckel/värde-system för TeX och LaTeX', 'soul': 'Avstavning vid spärrning, understrykning med mera', 'stretchy': 'Makron för tänjbara TeX-symboler', 'swrule': 'Linjer som är tjockare på mitten än vid ändarna', 'systeme': 'Formatera ekvationssystem', 'tabto-generic': 'Tabulera till en uppmätt position på raden', 'termmenu': 'Stöd för terminalbaserade menyer med expl3', 'tex-ps': 'Generella makron och tillägg för TeX till PostScript', 'tex4ht': 'Konvertera (La)TeX till HTML/XML', 'texapi': 'Makron för att skriva formatoberoende paket', 'texdate': 'Utskrift, formatering och hantering av datum i TeX', 'texdimens': 'Omvandla TeX-dimensioner till decimaltal', 'timetable': 'Skapa tidtabeller', 'tokmap': 'Iterera expanderbart över en tokenlista utan att tappa blanksteg eller klamrade grupper', 'tokstools': 'Verktyg för att hantera token', 'tracklang': 'Håll reda på språk och dialekter', 'transparent-io': 'Visa filnamn som används i \\input, \\openin eller \\openout för godkännande', 'treetex': 'Rita träd', 'trigonometry': 'Demonstrationskod för cos och sin i TeX-makron', 'tuple': 'Expanderbara operationer för talföljder', 'ulem': 'Paket för understrykning', 'upca': 'Skriv ut UPC-A-streckkoder', 'varisize': 'Ändra typsnittsstorlek i Plain TeX', 'visualtoks': 'Sätt visualiseringar av tokenlistor i TeXbook-stil', 'xii': 'Jultrams (engelska)', 'xii-lat': 'Jultrams (latin)', 'xintsession': 'Interaktiva beräkningssessioner med bråk, flyttal och polynom', 'xlop': 'Beräkna och visa räkneoperationer', 'yax': 'Ännu ett nyckelsystem', 'zztex': 'En komplett TeX-makrosamling för böcker, tidskrifter och handböcker'}

with __import__('sqlite3').connect(__import__('pathlib').Path('.ddtp-offline-review/queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True) as db:
 row = db.execute('SELECT item FROM jobs WHERE package=? AND source=? LIMIT 1', ('texlive-plain-generic', EXPECTED_SOURCE['texlive-plain-generic'])).fetchone()
 if not row:
  raise ValueError('Pinned source not found')
 source = json.loads(row[0])['original_long']
 parts = __import__('re').split(r'\n[ \t]*\.[ \t]*\n', source)[2:]
 names = [p.split(' --', 1)[0].strip() for p in parts]
 if len(names) != len(ENTRIES) or set(names) != set(ENTRIES):
  raise ValueError('CTAN entry mismatch')
 paragraphs = ['Tilläggspaket och makron som fungerar med Plain TeX, ofta även LaTeX och ibland andra format.', 'Detta paket innehåller följande CTAN-paket:']
 paragraphs.extend(name + ' --' + (' ' + ENTRIES[name] if ENTRIES[name] else '') for name in names)
 TEXT = {'texlive-plain-generic': ('TeX Live: generella Plain TeX-paket', paragraphs)}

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
