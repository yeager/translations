#!/usr/bin/env python3
"""Compare already corrected live owner text with its English source."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
_,old=current_submitted_index(root)
pre={r['package']:r for r in json.loads((root/'DDTP-priority-correction-preflight-004.json').read_text())}
notes={
'libclass-c3-componentised-perl':'Compared multiple base classes, C3 method resolution and the override limitation; preserved module identifiers.',
'libcontext-preserve-perl':'Compared scalar, list and void calling contexts and result modifications.',
'libtext-csv-xs-perl':'Compared CSV composition and parsing and wrapper selection; preserved module identifiers.',
'libclass-accessor-chained-perl':'Compared setter return of the object, getter return of the field and the mk_accessors interface.',
}
rows=[]; proofs=[]
for name,note in notes.items():
 p=pre[name]; previous=old[name]
 assert p['read_only'] and p['pending'] and p['owner']=='yeager' and p['source_matches']
 assert p['source_sha256']==p['live_source_sha256']==previous['source_sha256']==sha(previous['original_short'],previous['original_long'])
 assert p['previous_candidate_sha256']==candidate_sha(previous)
 row=dict(previous,candidate_short=p['live_short'],candidate_long=p['live_long'],review_stage='local_assistant_source_comparison',review_note=note)
 validate(row)
 assert not structure_issues(row['original_long'],row['candidate_long'])
 assert not issues(row)
 rows.append(row)
 proofs.append(dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(previous),method='read_only_live_owner_page',submitted_by_this_check=False,publication_verified=False,owner_observed='yeager',checked_at=p['checked_at'],note=note))
write_json(root/'DDTP-priority-live-reconciled-004.json',rows)
write_json(root/'DDTP-priority-live-reconciled-004-evidence.json',proofs)
print('Reconciled',len(rows))
