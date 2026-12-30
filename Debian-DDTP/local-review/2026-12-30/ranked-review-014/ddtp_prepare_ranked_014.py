#!/usr/bin/env python3
import json,textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
_,old=current_submitted_index(root)
corrections={
'libjansi1-java':('Java-bibliotek för att generera och tolka ANSI-escapesekvenser',[
'Jansi är ett litet Java-bibliotek som låter dig använda ANSI-escapesekvenser för att formatera konsolutdata på alla plattformar.',
'Jansi upptäcker vilket ANSI-stöd den anslutna terminalen erbjuder och döljer skillnaderna i stödet. När ett Java-program använder Jansi kan det alltid förutsätta att standardutmatnings- och standardfelströmmarna stöder ANSI-sekvenser.',
'Detta är version 1.x av biblioteket.']),
'liboping0':('C/C++-bibliotek för att generera ICMP ECHO_REQUESTs',[
'liboping kan pinga flera värdar parallellt med IPv4 eller IPv6 utan att användaren behöver hantera skillnaden. Gränssnittet är objektorienterat.',
'Paketet innehåller det delade biblioteket.'])
}
notes={'libstream-buffered-perl':'Compared arbitrary-length byte strings, seekable filehandles and PerlIO or temporary-file buffering.',
'liblingua-en-inflect-perl':'Compared pluralization, a/an selection, number-insensitive comparison and British and American English references.'}
out=[];obs=[];proof=[]
for p in json.loads((root/'DDTP-ranked-preflight-014.json').read_text()):
 n=p['package']; r=old[n]
 assert p['owner']=='yeager' and p['source_matches'] and p['previous_candidate_sha256']==candidate_sha(r)
 if n in corrections:
  assert p['previous_matches']
  short,paras=corrections[n]
  long='\n .\n'.join(textwrap.fill(t,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for t in paras)
  row=dict(r,candidate_short=short,candidate_long=long,translation_sha256=sha(p['live_short'],p['live_long']),language_checked=True,review_stage='yeager_local',review_note='Compared source and corrected ANSI terminal support or ICMP messaging terminology.',advisory_only=True)
  out.append(row)
 else:
  row=dict(r,candidate_short=p['live_short'],candidate_long=p['live_long'],review_stage='local_assistant_source_comparison',review_note=notes[n])
  obs.append(row)
  proof.append(dict(package=n,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(r),method='read_only_live_owner_page',submitted_by_this_check=False,publication_verified=False,owner_observed='yeager',checked_at=p['checked_at'],note=notes[n]))
 validate(row);assert not structure_issues(row['original_long'],row['candidate_long']);assert not issues(row),issues(row)
 assert row['original_long'].count('\n .\n')==row['candidate_long'].count('\n .\n')
write_json(root/'DDTP-ranked-owner-correction-014.json',out)
write_json(root/'DDTP-ranked-live-reconciled-014.json',obs)
write_json(root/'DDTP-ranked-live-reconciled-014-evidence.json',proof)
print(len(out),'corrections;',len(obs),'observations')
