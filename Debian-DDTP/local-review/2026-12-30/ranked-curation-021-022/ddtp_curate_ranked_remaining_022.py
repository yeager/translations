#!/usr/bin/env python3
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'firefox-esr-l10n-sl':('Slovenskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.',
'Detta paket innehåller lokaliseringen av Firefox ESR till slovenska.']),
'libeina1t64':('EFL-optimerade datatyper',[
'Eina-biblioteket implementerar ett API för datatyper på ett effektivt sätt. Det tillhandahåller också verktyg för att öppna delade bibliotek, hantera fel, konvertera typer, redovisa tid och hantera minnespooler.',
'Se dokumentationen för en lista över datatyper och verktyg som ingår.',
'Detta ingår i Enlightenment Foundation Libraries (EFL).'])
}
out=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-021.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n]
 long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
 row=dict(r,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  review_stage='yeager_local',advisory_only=True,review_note='Compared source paragraphs, product names and technical meaning; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 out.append(row)
write_json(root/'DDTP-ranked-curated-022.json',out)
print('Curated',len(out))
