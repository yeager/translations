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
EXPECTED_SOURCE = {'libjs-es5-shim': 'b3e9b971ac65bc32ead575655b76709f7246212237272a9ee143da05e67969d6', 'sway': 'e44eeb63eab1061d9cff01d956ad211028b9c411882b90c8437da992256c26fe', 'liblerc-dev': '1814edf0a6b3656b7a191ad24e16452a436be2d431e62db3c814f8c1183786d3', 'fonts-font-awesome-legacy': '1e9510fa90f6f0a1269d6fb0d4319ba07370fc9493a6c5a638bb9cb20a261064', 'python3-fastjsonschema': '5f516a434ed9d2bd506b8754ce0e94154ad56701fb7793dc7e90c7959f1bc6b2', 'gfortran': '5b0ecb9df11b465ca103673fef5de632340db3c7994aac2903679bd0e824b283', 'redshift': '547fd906f2a34109f96b86c1e9b8c800b4e5428e03c8b760604087f97b8346f4'}  # gitleaks:allow - public source SHA256
TEXT = {'libjs-es5-shim': ['kompatibilitetstillägg för ECMAScript 5 i äldre JavaScript-motorer (bibliotek)', ['Biblioteket es5-shim ändrar befintliga funktioner i en JavaScript-miljö så att den innehåller alla ECMAScript 5-metoder som kan emuleras troget med en äldre JavaScript-motor.', 'Delen es5-sham försöker komplettera stödet så långt det går, men för dessa metoder blir resultatet inte lika troget. Syftet är främst att undvika körningsfel. I många fall kan metoderna bara misslyckas utan felmeddelande.']], 'sway': ['i3-kompatibel Wayland-kompositor', ['sway (SirCmpwns Wayland-kompositor) är en kaklande Wayland-kompositor som kan ersätta fönsterhanteraren i3 för X11 direkt. Den fungerar med din befintliga i3-konfiguration och stöder de flesta av i3:s funktioner samt några ytterligare. Det innebär att den är en minimalistisk, kaklande fönsterhanterare.']], 'liblerc-dev': ['bibliotek för rasterkomprimering med begränsat fel (utvecklingsfiler)', ['LERC är ett bild- eller rasterformat med öppen källkod som stöder snabb kodning och avkodning för alla pixeltyper, inte enbart RGB eller Byte. Användaren anger det största tillåtna komprimeringsfelet per pixel vid kodningen, så att precisionen i den ursprungliga bilden bevaras inom de angivna felgränserna.', 'Detta är ett utvecklingspaket för LERC.']], 'fonts-font-awesome-legacy': ['fria ikonwebbtypsnitt från Font Awesome (äldre versioner 4, 5 och 6)', ['Font Awesome är Internets ikonbibliotek och verktygslåda, som används av miljontals formgivare, utvecklare och innehållsskapare.', 'För version 5 och 6 av Font Awesome, närmare bestämt 5.15.4 och 6.7.2, tillhandahåller detta paket typsnittet i formaten TTF och WOFF2. Paketet innehåller metadatafilen icons.yml men inga CSS-filer eller NodeJS-paket. Den aktuella typsnittsversionen finns i paketet fonts-font-awesome och NodeJS-paketet finns i paketen node-fortawesome-fontawesome-*.', 'För version 4.7.0 av Font Awesome tillhandahåller detta paket typsnittet i de ursprungliga formaten från uppströmsprojektet, men ombyggt från SVG-typsnittet. Paketet tillhandahåller också LESS-, SCSS- och CSS-filer, som äldre versioner av fonts-font-awesome gjorde, och de finns på samma platser som tidigare.', 'Typsnitten i detta paket byggs från SVG-källorna och är inte bit för bit identiska med uppströmsversionerna.']], 'python3-fastjsonschema': ['validering av JSON-dokument enligt JSON Schema-utkasten 04/06/07', ['Fastjsonschema implementerar validering av JSON-dokument enligt JSON Schema.', 'Biblioteket implementerar utkasten 04, 06 och 07 av JSON Schema.', 'Huvudsyftet är att ha en mycket snabb implementation.', 'Detta paket installerar biblioteket för Python 3.']], 'gfortran': ['GNU Fortran 95-kompilator', ['Detta är GNU Fortran 95-kompilatorn, som kompilerar Fortran 95 på plattformar som stöds av gcc-kompilatorn. Den använder gcc:s bakände för att generera optimerad kod.', 'Detta är ett beroendepaket som tillhandahåller standardkompilatorn GNU Fortran 95.']], 'redshift': ['justerar skärmens färgtemperatur', ['Färgtemperaturen ställs in efter solens position. Olika färgtemperaturer används under natten och dagen. I skymningen och tidigt på morgonen övergår färgtemperaturen mjukt mellan natt- och dagtemperatur så att ögonen långsamt kan vänja sig.', 'Detta paket tillhandahåller grundprogrammet.']]}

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
