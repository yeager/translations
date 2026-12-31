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
EXPECTED_SOURCE = {'texlive-plain-generic': 'ab0f3b10fd6bf774bcbd89011c11dae44d192c65559b1361025f5738526475f1'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-plain-generic': ['TeX Live – paket för Plain (La)TeX', ['Tilläggspaket och makron som fungerar med Plain TeX, ofta med LaTeX och ibland med andra format.', 'Detta paket innehåller följande CTAN-paket:', 'abbr – Enkla makron för förkortningar i Plain TeX och LaTeX', 'abstyles – Anpassningsbara BibTeX-stilar', 'advice – Utöka kommandon och miljöer', 'apnum – Tal med godtycklig precision implementerade med TeX-makron', 'autoaligne – Justera termer och led i matematiska uttryck', 'barr – Diagrammakron av Michael Barr', 'bitelist – Dela listor i TeX:s mun', 'borceux – Diagrammakron av Francois Borceux', 'c-pascal – Typsätt Python-, C- och Pascal-program', 'calcfrac – Beräkna värdet av ett uttryck som innehåller bråk', 'catcodes – Allmän hantering av TeX:s kategorikoder', 'chronosys – Rita tidslinjediagram', 'collargs – Samla argumenten till valfritt kommando', 'colorsep – Färgseparation', 'comment2tex – Infoga kommenterade källkodsfiler som LaTeX-listningar', 'compare – Jämför två strängar', 'crossrefenum – Smidig typsättning av numrerade korshänvisningar i olika TeX-format', 'cweb-old', 'dinat – Bibliografistil för tyska texter', 'dirtree – Visa träd i stil med Utforskaren i Windows', 'docbytex – Skapa dokumentation från källkod', 'dowith – Tillämpa ett kommando på en lista med poster', 'eijkhout – Victor Eijkhouts paket', 'encxvlna – Infoga hårda blanksteg med encTeX', 'eoldef – Definiera kommandon som tar hela källraden som argument', 'epigram – Visa korta citat', 'epsf – Enkla makron för att infoga EPS', 'epsf-dvipdfmx – Plain TeX-fil för att använda epsf.tex med (x)dvipdfmx', 'etoolbox-generic – Inläsare för etoolbox.sty i andra format än LaTeX', 'expex-acro – Omslag för paketet expex', 'expkv-bundle – En expanderbar key=val-implementation med tillhörande verktyg', 'fenixpar – Engångsändringar av tokenregister som \\\\everypar', 'figflow – Låt text flöda runt en figur', 'fixpdfmag – Korrigera förstoringen i pdfTeX', 'fltpoint – Enkel flyttalsaritmetik', 'fntproof – Programmerbar generator för testmönster av teckensnitt', 'font-change – Makron för att ändra text- och matematikteckensnitt i Plain TeX', 'fontch – Ändra teckensnitt, storlekar och kodningar i Plain TeX', 'fontname – System för att namnge teckensnitt i TeX', 'gates – Stöd för att skriva modulär och anpassningsbar kod', 'getoptk – Definiera makron med avancerade alternativ', 'gfnotation – Typsätt Gottlob Freges notation i Plain TeX', 'gobble – Fler gobble-makron för Plain TeX och LaTeX', 'graphics-pln – Grafik i LaTeX-stil för användare av Plain TeX', 'gtl – Hantering av generaliserade tokenlistor', 'hlist – Horisontella och kolumnindelade listor', 'hyplain – Grundläggande stöd för flera språk i Plain TeX', 'ifis-macros – Kontrollera om en indatasträng är ett tal eller en dimension för TeX', 'inputnormalization – Omslag för indatanormalisering i XeTeX och LuaTeX', 'insbox – Infoga bilder och boxar i stycken', 'js-misc – Blandade makron av Joachim Schrod', 'kastrup – Konvertera tal till binär, oktal och hexadecimal form', 'lambda-lists – Listor i TeX:s mun', 'langcode – Enkla språkberoende inställningar utifrån språkkoder', 'lecturer – Presentationer på skärm i nästan alla format', 'letterspacing – Teckenavstånd', 'librarian – Verktyg för att skapa bibliografier i TeX', 'listofitems – Hämta poster i listor med ett avgränsningstecken som användaren anger', 'localloc – Makron för lokal tilldelning av TeX-register', 'mathdots – Kommandon som skapar punkter i matematik med hänsyn till teckenstorleken', 'measurebox – Exakta mått på glyfer', 'metatex – Infoga Metafont-bilder i TeX-källkod', 'midnight – En uppsättning användbara makroverktyg', 'mkpattern – Verktyg för att skapa avstavningsmönster', 'mlawriter – Skriv dokument i MLA-stil i Plain TeX', 'modulus – Operator för icke-förstörande modulo och heltalskvot i TeX', 'multido – En loopfunktion för generell TeX', 'namedef – TeX-definitioner med namngivna parametrar', 'navigator – PDF-funktioner för olika format och motorer', 'newsletr – Makron för att skapa nyhetsbrev med Plain TeX', 'nth – Skapa engelska ordningstal', 'ofs – Makron för hantering av stora teckensnittssamlingar', 'olsak-misc – Samling Plain TeX-makron av Petr Olsak', 'outerhbox – Samla horisontellt material som ska bidra till ett stycke', 'path – Typsätt banor så att de kan brytas', 'pdf-trans – En uppsättning makron för olika transformationer av TeX-boxar', 'pdfmsym – PDF-matematiksymboler – olika ritade matematiska symboler', 'pdftoolbox – Verktygslåda för att skapa dokument med plain-pdfTeX', 'pitex – Dokumentationsmakron', 'placeins-plain – Infogningar som behåller sin plats', 'plain-grid – Fyra uppsättningar makron för typsättning på baslinjerutnät', 'plain-widow – Tre utmatningsrutiner som utökar \\\\plainoutput', 'plainpkg – Ett minimalt sätt att skapa generella paket', 'plipsum – ”Lorem ipsum” för utvecklare i Plain TeX', 'plnfss – Val av teckensnitt i Plain TeX', "plstmary – Stöd för teckensnittet St. Mary's Road i Plain TeX", 'poormanlog – Logaritmer och potenser med (nästan) 9 siffror', 'present – Presentationer med Plain TeX', 'pwebmac – Samordnade WEB-makron för DVI- och PDF-utdata', 'random – Skapa ”slumptal” i TeX', 'randomlist – Hantera databas, loopar och slumptal för att skapa personliga övningar', 'resumemac – Plain TeX-makron för meritförteckningar', 'ruler – En typografisk linjal för TeX', 'schemata – Skriv ut ämnesdiagram', 'shade – Skugga delar av text', 'simplekv – Ett enkelt nyckel/värde-system för TeX och LaTeX', 'soul – Avstavning för teckenjustering, understrykning med mera', 'stretchy – Makron för att skapa tänjbara TeX-symboler', 'swrule – Linjer som är tjockare i mitten än vid ändarna', 'systeme – Formatera ekvationssystem', 'tabto-generic – ”Tabbning” till en uppmätt position på raden', 'termmenu – Stöd för terminalbaserade menyer med expl3', 'tex-ps – Generella makron och tillägg för TeX till PostScript', 'tex4ht – Konvertera (La)TeX till HTML/XML', 'texapi – Makron för att skriva formatoberoende paket', 'texdate – Utskrift, formatering och hantering av datum i TeX', 'texdimens – Konvertera TeX-dimensioner till decimaltal', 'timetable – Skapa tidtabeller', 'tokmap – Iterera expanderbart över en tokenlista utan att tappa blanksteg eller grupper inom klamrar', 'tokstools – Verktyg för att hantera token', 'tracklang – Håll reda på språk och dialekter', 'transparent-io – Visa filnamnen som används i \\\\input, \\\\openin eller \\\\openout för godkännande', 'treetex – Rita träd', 'trigonometry – Demonstrationskod för cos och sin i TeX-makron', 'tuple – Expanderbara operationer för talföljder', 'ulem – Paket för understrykning', 'upca – Skriv ut streckkoder i formatet UPC-A', 'varisize – Ändra teckenstorlek i Plain TeX', 'visualtoks – Typsätt visualiseringar av tokenlistor i TeXbook-stil', 'xii – Julkrafs på engelska', 'xii-lat – Julkrafs på latin', 'xintsession – Interaktiva beräkningssessioner med bråk, flyttal och polynom', 'xlop – Beräkna och visa aritmetiska operationer', 'yax – Ännu ett nyckelsystem', 'zztex – Ett komplett TeX-makropaket för böcker, tidskrifter och handböcker']]}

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
