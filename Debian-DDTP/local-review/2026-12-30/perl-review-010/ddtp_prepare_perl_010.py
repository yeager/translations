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
notes={
'libclass-load-xs-perl':'Compared Class::Load::XS, runtime class loading and API reference.',
'libcrypt-urandom-perl':'Compared non-blocking randomness, strongest available source and /dev/urandom.',
'libcyrus-imap-perl':'Compared Cyrus::IMAP, imclient, cyradm, authentication limitations and Cyrus::SIEVE.',
}
obs=[];proof=[];cor=[]
for p in json.loads((root/'DDTP-perl-preflight-009.json').read_text()):
 n=p['package']; r=old[n]
 assert p['owner']=='yeager' and p['source_matches'] and p['previous_candidate_sha256']==candidate_sha(r)
 row=dict(r,candidate_short=p['live_short'],candidate_long=p['live_long'],review_stage='local_assistant_source_comparison',review_note=notes.get(n,'Compared SQL engine and base class behavior.'))
 if n=='libsql-statement-perl':
  row['candidate_long']=row['candidate_long'].replace('Modulen är användbar som basklass','Modulen är inte användbar i sig, men fungerar som basklass')
  row['candidate_long']=textwrap.fill(' '.join(row['candidate_long'].split()),width=75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False)
  row.update(translation_sha256=sha(p['live_short'],p['live_long']),review_stage='yeager_local',language_checked=True)
  cor.append(row)
 else:
  obs.append(row)
  proof.append(dict(package=n,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(r),method='read_only_live_owner_page',submitted_by_this_check=False,publication_verified=False,owner_observed='yeager',checked_at=p['checked_at'],note=notes[n]))
 validate(row);assert not structure_issues(row['original_long'],row['candidate_long']);assert not issues(row),issues(row)
write_json(root/'DDTP-perl-live-reconciled-010.json',obs)
write_json(root/'DDTP-perl-live-reconciled-010-evidence.json',proof)
write_json(root/'DDTP-perl-owner-correction-010.json',cor)
print(len(obs),'observations;',len(cor),'corrections')
