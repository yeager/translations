#!/usr/bin/env python3
"""Compare the freshly checked Tcl/Tk descriptions with their English sources."""
import json,textwrap,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
TEXT={
 'tk-table':('Tabelltillägg för Tcl/Tk',[
  'Ger stöd för tabeller och matriser i Tcl/Tk. Komponentens grundläggande funktioner är följande. * flerradiga celler * stöd för inbäddade fönster (ett per cell) * celler som sträcker sig över flera rader och kolumner * variabel kolumnbredd och radhöjd (kan ändras interaktivt) * rad- och kolumnrubriker * flera datakällor ((Tcl-array || Tcl-kommando) &| intern cachning) * stöd för vanliga Tk-reliefer, typsnitt, färger med mera * stöd för rullningslister i x- och y-led * stilar med taggar per rad, kolumn eller cell för att ändra utseendet * redigering i celler som skickar tillbaka värdet till datakällan * stöd för avaktiverade (skrivskyddade) tabeller eller celler via taggar * flera markeringslägen med en ”aktiv” cell * flera ritsätt för bästa prestanda i större tabeller * valfria blinkningar när något uppdateras * stöd för cellvalidering * fungerar överallt där Tk fungerar, inklusive Windows och Mac!',
  'Detta paket innehåller versionerna av komponenten för Tk 8.6 och Tk 9.1.']),
 'tkblt':('Bibliotek med grafiktillägg för Tcl/Tk',[
  'TkBLT är en version av BLT Toolkit av George A. Howlett, anpassad för Tcl/Tk 8.6 och 9.1. Det tillhandahåller komponenterna Graph och Barchart samt Tcl-kommandot Vector.']),
 'tkblt-dev':('Bibliotek med grafiktillägg för Tcl/Tk – utvecklingsfiler',[
  'TkBLT är en version av BLT Toolkit av George A. Howlett, anpassad för Tcl/Tk 8.6 och 9.1. Det tillhandahåller komponenterna Graph och Barchart samt Tcl-kommandot Vector.',
  'Detta paket innehåller headerfilerna och paketets stubbibliotek.']),
}
def main():
 rows=json.loads((ROOT/'DDTP-review-workbench-fallback-076.json').read_text())
 out=[]
 for row in rows:
  name=row['package']
  if name not in TEXT:continue
  assert row['live_source_checked'] and row['status']=='language_review'
  assert sha(row['original_short'],row['original_long'])==row['source_sha256']
  assert not requires_scope_review(row['original_short'],row['original_long'])
  assert not RISK.search(row['original_short']+' '+row['original_long'])
  short,paras=TEXT[name]
  def wrap(p):
   options=dict(break_long_words=False,break_on_hyphens=False)
   if name=='tk-table' and ' * ' in p:
    intro,*bullets=p.split(' * ')
    return '\n'.join([textwrap.fill(intro,75,initial_indent=' ',subsequent_indent=' ',**options),
      *(textwrap.fill(b,75,initial_indent='  * ',subsequent_indent='    ',**options) for b in bullets)])
   return textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',**options)
  long='\n .\n'.join(wrap(p) for p in paras)
  item=dict(row,candidate_short=short,candidate_long=long,language_checked=True,
    second_pass_checked=True,review_stage='yeager_local',checked_at=time.time(),
    review_note='Assistant compared the Tcl/Tk descriptions, preserving widget names, versions and data-source notation.')
  validate(item)
  assert not structure_issues(row['original_long'],long) and not issues(item)
  out.append(item)
 assert len(out)==len(TEXT)
 path=ROOT/'DDTP-ranked-curated-tk-093.json'
 if path.exists():raise FileExistsError(path)
 write_json(path,out)
 print('Source compared',len(out))
if __name__=='__main__':main()
