#!/usr/bin/env python3
"""Source-compared corrections for common compression and database libraries."""
import fcntl
import json
import textwrap
import time
from ddtp_workbench_semantic_stage import ROOT, LOG, complete_records, stage, source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_submitted_revisions import current_submitted_index

TEXT = {
 'ruby-mustermann': ('Använd mönster som reguljära uttryck', [
  'Bibliotek med mönster som beter sig som reguljära uttryck.',
  'Mustermann omvandlar ett mönster angivet som en sträng till ett objekt som beter sig som ett reguljärt uttryck och har jämförbara prestanda.'],
  'Compared string patterns and regular expression behavior.'),
 'autopkgtest': ('Automatisk testning av installerade Debianpaket', [
  'Autopkgtest kör tester på binärpaket. Testerna körs på paketet när det är installerat i en testmiljö, som kan tillhandahållas av ett virtualiserings- eller isoleringssystem. Testerna förväntas finnas i motsvarande Debian-källkodspaket.',
  'Se autopkgtest(1) och /usr/share/doc/autopkgtest. Beroende på vilken virtualiseringsserver du vill använda kan du behöva installera ytterligare paket.',
  'För att generera tester för välkända källkodspaket, till exempel Perl- och Ruby-bibliotek, bör du installera paketet autodep8.'],
  'Compared installed-package testing, testbed, documentation and autodep8.'),
 'node-busboy': ('Node.js-modul för tolkning av inkommande HTML-formulärdata', [
  'busboy är en mycket använd och lättanvänd tolk för HTML-formulärdata. Den kan tolka formulärdata, inklusive uppladdade filer.',
  'Node.js är en händelsebaserad JavaScript-motor för serversidan.'],
  'Compared form parsing, uploaded files and Node.js.'),
 'node-fortawesome-fontawesome-free': ('Ramverk med ikoniskt typsnitt, CSS och SVG', [
  'Font Awesome är webbens ikonbibliotek och verktygslåda och används av miljontals formgivare, utvecklare och innehållsskapare.',
  'Detta paket tillhandahåller Font Awesome-ikoner i olika format.'],
  'Compared framework components and icon formats.'),
 'r-cran-tensora': ('Avancerad tensoraritmetik med namngivna index i GNU R', [
  'Tillhandahåller hjälpfunktioner för avancerad linjär algebra med tensorer och beräkningar med datauppsättningar av tensorer på en högre abstraktionsnivå. Det omfattar Einstein- och Riemannkonventioner för summering, indexförflyttning, kovarianta och kontravarianta index samt parallella beräkningar på tensorföljder.'],
  'Compared tensor arithmetic, summation conventions and index operations.'),
 'newsboat': ('RSS-läsare för textkonsolen med poddstöd', [
  'newsboat är en RSS/Atom-flödesläsare för textkonsolen. Den stöder import och export av OPML, poddar via följeprogrammet podboat och kan fungera som klient för olika flödessamlare (TT-RSS, The Old Reader, Newsblur, FeedHQ, ownCloud/nextCloud News). Gränssnittet är inspirerat av mutt och slrn.',
  'Efterträdare till newsbeuter.'],
  'Compared feed formats, companion program, aggregators and predecessor.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as stage_lock, \
      (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit_lock:
  fcntl.flock(stage_lock, fcntl.LOCK_EX)
  fcntl.flock(submit_lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  originals={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-572.json').read_text())}
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   if name in receipts:
    print(name,'already submitted; correction requires live reconciliation')
    continue
   old=originals[name]
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for row,_ in selected:
   old=originals[row['package']]
   flag(row['package'],'manual_hold','Superseded by source-compared grammar and terminology correction',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
