#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'scribus': '4fbf1969a2cd8cdc213bbe9ef5a2988afc53c5da3c177a7e50ea77a3fb7dbdae', 'qalculate-gtk': 'e2ad66928220b62db6d5a04f25a187033d8193cdd7c659466d98842bf548d209', 'libfreehep-graphicsio-java': '24808941780a2b381a04b39fe91c8855759d5118eccba46038b02a2a5962a435', 'luametatex': '19d224965065ed8cb4373a0184aea2c289d7193b1cd76df78255e0a242b88676'}
TEXT = {'scribus': ['Sidlayoutprogram för skrivbordet med öppen källkod', ['Scribus är ett sidlayoutprogram med öppen källkod för skrivbordet. Målet är att producera PDF- och PostScript-filer av professionell tryckkvalitet.', 'Scribus kan användas för många uppgifter, från broschyrer, tidningar, tidskrifter, nyhetsbrev och affischer till teknisk dokumentation.', 'Scribus stöder professionella funktioner för desktop publishing, såsom CMYK-färg och färghantering för skärmkorrektur inför färgutskrifter av hög kvalitet, flexibla alternativ för att skapa PDF, import och export av Encapsulated PostScript och skapande av fyra färgseparationer. EPS/PS och SVG kan importeras som inbyggd vektorgrafik. Unicode-text, inklusive skriftsystem som skrivs från höger till vänster såsom arabiska och hebreiska, stöds via FreeType. Bildformat som kan placeras i Scribus omfattar PDF, Encapsulated PostScript (EPS), TIFF, JPEG, PNG och X PixMap (XPM) samt alla bitmapformat som Qt5 stöder.', 'För att använda renderingsramar behöver du installera paketet texlive-latex-recommended (rekommenderas).']], 'qalculate-gtk': ['Kraftfull och lättanvänd skrivbordskalkylator – GTK+-version', ['Qalculate! är litet och lätt att använda men har stor kraft och mångsidighet. Funktionerna omfattar anpassningsbara funktioner, enheter, godtycklig precision, plottning och ett grafiskt gränssnitt med feltolerant inmatning av uttryck på en rad. Det stöder även traditionella knappar som tillval.', 'Detta paket innehåller GTK+-gränssnittet för Qalculate!']], 'libfreehep-graphicsio-java': ['FreeHEP GraphicsIO-bibliotekets grunddel', ['Paketet Vector Graphics i FreeHEP Java Library gör det möjligt för alla Java-program att exportera till en mängd vektor- och bitmappsformat. Vektorformaten omfattar Encapsulated PostScript (EPS), Portable Document Format (PDF), Enhanced Meta Format (EMF), Scalable Vector Graphics (SVG) och Flash (SWF). Bildformaten omfattar GIF, PNG, JPG och PPM.', 'Detta paket innehåller grundbiblioteket FreeHEP GraphicsIO.']], 'luametatex': ['Lättviktig variant av LuaTeX', ['LuaMetaTeX är en lättviktig variant av LuaTeX. Programmet har sitt ursprung i delar av TeX (originalprogrammet), eTeX (vissa tillägg), pdfTeX (fler tillägg), Aleph (baserat på Omega, skrivriktningar) och naturligtvis LuaTeX (många saker).', 'Detta är en fortsättning på LuaTeX-projektet. Källkoden betraktas som en del av ConTeXt-distributionen och hanteras av ConTeXt-utvecklingsteamet och ConTeXt-användargruppen. På så sätt kan man garantera att motorn och detta TeX-makropaket fungerar tillsammans som förväntat. Tanken är att användarna enkelt ska kunna kompilera källkoden själva och på så sätt få en långsiktigt garanterad, minimal TeX-baserad installation. Eftersom hanteringsskripten är skrivna i Lua behövs bara en binärfil för att hantera ConTeXt-distributionen.', 'I källkoden försökte man hålla sig nära föregångarna LuaTeX, pdfTeX, eTeX och TeX, men med tiden har tilläggen lett till betydande skillnader. Det finns nya primitiva operationer och delmekanismer, större kontroll över det interna arbetet och typsnittshanteringen överlåts till största delen åt Lua. Det finns ingen inbyggd bakände. Kodbasen är självständig och har inga beroenden till externa bibliotek och kommer inte heller att få några. Prestanda och minnesanvändning har optimerats och tilläggen jämfört med LuaTeX har ingen negativ inverkan.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
