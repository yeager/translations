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
EXPECTED_SOURCE = {'freecad-common': '3bb9b827be1e698ca53c8dfd1a4f27f9da87239b5549ba3f9ecace2906ca8716', 'black': '581747574ce498428a55a8efd22c7b287fdff0cca28cf03ef9ba68ff0c72754f', 'libsnapd-glib-2-1': '443c10eedd5599fc0b71e4bafc1edcb06d2151318558705661c78cf84428e67d', 'libibumad3': '5aecd358b209538d658427a28ca54bfc38dea8a266fb3c8f8782689ef466352c', 'libcommons-codec-java': '19e6bed1dcaf7a978a632b9ac1a039756ba9637d34320757c4d50c8c54e96222', 'python3-jupyter-client': 'd949349d8a851df5dc64adc6a8bc06986ddb40948c9a633debe558e1fa2b5d93', 'gcc-avr': 'e754df3387d8ac0da4262d37c838b4de3e5e99b9bf4b352d06c928525b13f639'}  # gitleaks:allow - public source SHA256
TEXT = {'freecad-common': ['utbyggbart CAx-program med öppen källkod – gemensamma filer', ['FreeCAD är ett CAx-RAD-program med öppen källkod baserat på OpenCasCade, Qt och Python. Det har bland annat stöd för makroinspelning, arbetsbänkar, körning som server och dynamiskt inläsbara programtillägg och är utformat för att vara plattformsoberoende.', 'För närvarande kan FreeCAD importera och visa CAD-modeller i formaten IGES, STEP och BRep samt polygonnät i STL, BMS, AST och Wavefront OBJ. Redigerings- och modelleringsfunktionerna är för närvarande något begränsade.', 'Detta paket innehåller gemensamma filer och resurser för FreeCAD.']], 'black': ['konsekvent kodformaterare för Python (Python 3)', ['Black är en konsekvent kodformaterare för Python. Genom att använda den lämnar du ifrån dig kontrollen över handformateringens detaljer. I gengäld får du snabbhet, förutsägbara resultat och slipper pycodestyles påpekanden om formatering. Du sparar tid och mental energi till viktigare saker.', 'Kod som formaterats med Black ser likadan ut oavsett vilket projekt du läser. Efter ett tag märker du knappt formateringen och kan i stället koncentrera dig på innehållet.', 'Black gör kodgranskning snabbare genom att skapa så små ändringsskillnader som möjligt.']], 'libsnapd-glib-2-1': ['GLib-bibliotek för snapd', ['snapd-glib är ett bibliotek som låter GLib-baserade program få åtkomst till snapd, bakgrundsprocessen som styr Snaps.', 'Snaps är ”universella” paket som fungerar på många olika Linux-system och möjliggör säker distribution av de senaste programmen och verktygen för moln, servrar, skrivbord och sakernas internet.']], 'libibumad3': ['bibliotek för InfiniBand Management Datagram i användarrymden (uMAD)', ['libibumad tillhandahåller funktioner för InfiniBand Management Datagram (uMAD) i användarrymden ovanpå uMAD-modulerna i kärnan. Dessa används av InfiniBands diagnostik- och hanteringsverktyg.', 'Detta paket innehåller det delade biblioteket.']], 'libcommons-codec-java': ['kodare och avkodare för bland annat Base64 och hexadecimal kodning', ['Paketet codec innehåller enkla kodare och avkodare för olika format som Base64 och hexadecimal kodning. Utöver dessa ofta använda kodare och avkodare innehåller codec-paketet även en samling verktyg för fonetisk kodning.', 'Detta ingår i Apache Commons-projektet.']], 'python3-jupyter-client': ['klient-API:er för Jupyter-protokollet (Python 3)', ['Denna programvarukomponent innehåller referensimplementationen av Jupyter-protokollet. Den tillhandahåller också klient- och kärnhanterings-API:er för arbete med kärnor, ingångspunkten ”jupyter kernelspec” för att installera kärnspecifikationer som används av Jupyters gränssnitt samt ”jupyter run” för att köra ett skript på en Jupyter-kärna.', 'Detta paket installerar biblioteket för Python 3.']], 'gcc-avr': ['GNU C-kompilator (korskompilator för avr)', ['Detta är GNU C-kompilatorn, en förhållandevis portabel optimerande kompilator som stöder flera språk. Detta paket innehåller stöd för C.']]}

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
