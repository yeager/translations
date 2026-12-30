#!/usr/bin/env python3
"""Source comparison for four flagged descriptions."""
import json,textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
pre={p['package']:p for p in json.loads((root/'DDTP-language-preflight-006.json').read_text())}
corrections={
'libgtest-dev':('Googles ramverk för att skriva C++-tester',
'Googles ramverk för att skriva C++-tester på en mängd olika plattformar. '
'Det bygger på xUnit-arkitekturen och stöder automatisk testupptäckt, ett stort '
'antal assertioner, användardefinierade assertioner, dödstester, fatala och '
'icke-fatala fel, värde- och typparametriserade tester, olika alternativ för '
'att köra testerna samt generering av XML-testrapporter.'),
'matekbd-keyboard-display':('Visa tangentbordslayouter i MATE',
'Ett program för att förhandsgranska tangentbordslayouter på MATE-skrivbordet. '
'Det använder biblioteket libmatekbd på liknande sätt som '
'gkbd-keyboard-display och libgnomekbd.'),
}
notes={
'libarray-utils-perl':'Compared pure-Perl list manipulation and the reason for sharing utility routines.',
'libtext-markdown-perl':'Compared the alternative implementation, Markdown syntax and embedded HTML examples.',
}
out=[]; observed=[]; proofs=[]
for n,(short,long) in corrections.items():
 p=pre[n];assert p['owner']=='yeager' and p['source_matches'] and p['previous_matches']
 long='\n'.join(' '+x for x in textwrap.wrap(long,76,break_on_hyphens=False))
 r=dict(package=n,original_short=p['source_short'],original_long=p['source_long'],source_sha256=p['source_sha256'],candidate_short=short,candidate_long=long,translation_sha256=sha(p['live_short'],p['live_long']),language_checked=True,review_stage='yeager_local',review_note='Compared source and corrected Swedish compounds and technical terminology.',advisory_only=True)
 validate(r);assert not structure_issues(r['original_long'],long);assert not issues(r),issues(r)
 out.append(r)
from ddtp_current_submitted_revisions import current_submitted_index
_,old=current_submitted_index(root)
for n,note in notes.items():
 p=pre[n];r=old[n]
 assert p['owner']=='yeager' and p['source_matches'] and p['previous_candidate_sha256']==candidate_sha(r)
 row=dict(r,candidate_short=p['live_short'],candidate_long=p['live_long'],review_stage='local_assistant_source_comparison',review_note=note)
 validate(row);assert not structure_issues(row['original_long'],row['candidate_long']);assert not issues(row),issues(row)
 observed.append(row)
 proofs.append(dict(package=n,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(r),method='read_only_live_owner_page',submitted_by_this_check=False,publication_verified=False,owner_observed='yeager',checked_at=p['checked_at'],note=note))
write_json(root/'DDTP-language-owner-correction-008.json',out)
write_json(root/'DDTP-language-live-reconciled-008.json',observed)
write_json(root/'DDTP-language-live-reconciled-008-evidence.json',proofs)
print('Prepared',len(out),'corrections;',len(observed),'observations')
