#!/usr/bin/env python3
"""Bind observed pending/public text to source comparisons without posting."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_verify_public import public_description

root=Path(__file__).resolve().parent
records,old=current_submitted_index(root)
pending={r['package']:r for r in json.loads((root/'DDTP-priority-correction-preflight-003.json').read_text())}
public={r['package']:r for r in json.loads((root/'DDTP-priority-public-preflight-003.json').read_text())}
notes={
 'libclass-accessor-grouped-perl':'Compared Perl module names, grouped accessors and getter/setter behavior.',
 'libfile-next-perl':'Compared File::Next, taint mode, book title and URL.',
 'libaprutil1t64':'Compared the APR and APR Util roles and translated the short description.',
}
rows=[];proofs=[]
for name,note in notes.items():
 previous=old[name]
 if pending.get(name,{}).get('pending'):
  p=pending[name]
  assert p['owner']=='yeager' and p['source_matches'] and p['pending'] and p['read_only']
  short,long=p['live_short'],p['live_long']
  method='read_only_live_owner_page';published=False
 else:
  p=public[name]
  assert p['source_current'] and p['read_only'] and p['status']=='different_or_missing'
  _,short,long=public_description(name,p['description_id'])
  assert short and long
  method='read_only_public_page';published=True
 assert p['source_sha256']==previous['source_sha256']
 assert p['previous_candidate_sha256']==candidate_sha(previous)
 row=dict(previous,candidate_short=short,candidate_long=long,
          review_stage='local_assistant_source_comparison',review_note=note)
 validate(row)
 assert not structure_issues(row['original_long'],row['candidate_long'])
 assert not issues(row)
 rows.append(row)
 proof=dict(package=name,source_sha256=row['source_sha256'],
  candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(previous),
  method=method,submitted_by_this_check=False,publication_verified=published,
  checked_at=p['checked_at'],note=note)
 if published:
  proof['description_id']=p['description_id']
  proof['source_current_verified']=p['source_current']
 else:proof['owner_observed']='yeager'
 proofs.append(proof)
write_json(root/'DDTP-priority-live-reconciled-003.json',rows)
write_json(root/'DDTP-priority-live-reconciled-003-evidence.json',proofs)
print('Reconciled',len(rows),'observations without submitting')
