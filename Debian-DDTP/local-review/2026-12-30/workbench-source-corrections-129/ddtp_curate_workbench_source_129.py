#!/usr/bin/env python3
"""Stage assistant source comparisons for selected workbench drafts."""
import textwrap,time,json,fcntl
from pathlib import Path
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libkf6threadweaver6':('ThreadWeaver – bibliotek för flertrådad programmering i Qt',[
  'ThreadWeaver är ett hjälpverktyg för flertrådad programmering. Det använder ett jobbaserat gränssnitt för att köa uppgifter och utföra dem effektivt. Du delar upp arbetsbelastningen i jobb och anger beroendena mellan dem. ThreadWeaver räknar sedan ut hur arbetet bäst ska fördelas mellan trådarna inom de angivna resursgränserna.',
  'Detta paket ingår i KDE Frameworks 6.'],
  'Compared job queue, dependencies, thread distribution and resource limits; corrected Swedish grammar.'),
 'node-jquery-ui':('JavaScript-gränssnittsbibliotek för dynamiska webbappar (NodeJs)',[
  'jQuery UI tillhandahåller abstraktioner för interaktion och animering på låg nivå, avancerade effekter och tematiserbara komponenter på hög nivå. De bygger på JavaScript-biblioteket jQuery och kan användas för att skapa mycket interaktiva webbapplikationer.',
  'Node.js är en händelsebaserad JavaScript-motor på serversidan.'],
  'Compared interaction, animation, effects, widgets, jQuery and server-side Node.js.'),
 'remmina-plugin-spice':('Spice-insticksprogram för Remmina',[
  'Remmina är en klient för fjärrskrivbord som är skriven i GTK+. Den är avsedd för systemadministratörer och resenärer som behöver arbeta med många fjärrdatorer, oavsett om de använder stora bildskärmar eller små nätböcker.',
  'Remmina stöder flera nätverksprotokoll i ett integrerat och enhetligt användargränssnitt.',
  'För närvarande stöds RDP, VNC, SPICE, WWW, X2Go, EXEC och SSH.',
  'Detta paket innehåller insticksprogrammet Spice för Remmina.'],
  'Compared client purpose, GTK+, target users, displays and all seven protocol identifiers.'),
 'r-cran-logspline':('GNU R-paket med rutiner för logsplinebaserad täthetsskattning',[
  'Paketet logspline tillhandahåller rutiner för logsplinebaserad täthetsskattning som bygger på algoritmen av Stone med flera (1997).'],
  'Compared logspline density estimation, algorithm attribution and year.')
}
def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads(EVIDENCE.read_text())}
  latest={}
  for entry in complete_records(LOG):
   if entry.get('package') in TEXT and entry.get('item') and not entry.get('parent_sha256'):
    latest[entry['package']]=entry
  selected=[]; old=[]
  for n,(short,paras,note) in TEXT.items():
   assert n not in staged, n
   entry=latest[n]; original=entry['item']
   assert original.get('live_source_checked') and not source_held(original)
   assert sha(original['original_short'],original['original_long'])==original['source_sha256']
   assert candidate_sha(original)==entry['candidate_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(original,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), n
   assert candidate_sha(row)!=candidate_sha(original)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
   old.append(original)
  stage(selected)
  for r in old:
   flag(r['package'],'manual_hold','Superseded by source-compared grammar and terminology correction',
        r['source_sha256'],candidate_sha(r))
if __name__=='__main__':main()
