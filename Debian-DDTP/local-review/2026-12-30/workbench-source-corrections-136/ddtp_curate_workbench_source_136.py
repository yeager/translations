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
 'r-cran-datawizard':('Enkel databearbetning och statistiska omvandlingar',[
  'Detta resurssnåla paket hjälper till med centrala steg i en dataanalys: 1) bearbeta rådata till önskad form, 2) utföra förbehandling och statistiska omvandlingar och 3) beräkna statistiska sammanfattningar av datas egenskaper och fördelningar. Det fungerar också som underliggande verktyg för databearbetning i paket inom ekosystemet easystats. Referens: Patil med flera (2022) <doi:10.21105/joss.04684>.'],
  'Compared the three data analysis steps, easystats backend and DOI attribution.'),
 'r-cran-pbmcapply':('GNU R-paket för att följa Mc*pplys framsteg med en förloppsindikator',[
  'Detta resurssnåla GNU R-paket hjälper dig att följa och visualisera förloppet för parallella versioner av vektoriserade R-funktioner (mc*apply). Parallellisering (mc.core > 1) fungerar endast på *nix-system som stöder funktionen fork().'],
  'Compared mc*apply, mc.core threshold, Unix support and literal fork() identifier.'),
 'node-signal-exit':('Utlös en händelse oavsett hur en process avslutas',[
  'Utlös en händelse oavsett hur en process avslutas: när körningen når sitt slut, när process.exit(code) anropas uttryckligen, när process.kill(pid, sig) anropas eller när processen tar emot en dödlig signal utifrån.',
  'Node.js är en händelsebaserad JavaScript-motor på serversidan.'],
  'Compared all four process exit cases and preserved the two literal API calls.'),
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
