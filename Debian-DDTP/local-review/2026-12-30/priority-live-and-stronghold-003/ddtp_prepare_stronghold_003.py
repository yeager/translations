#!/usr/bin/env python3
"""Prepare a source-compared correction for the pending Stronghold description."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

root=Path(__file__).resolve().parent
name='python3-django-stronghold'
_,old=current_submitted_index(root)
row=old[name]
pre=next(r for r in json.loads((root/'DDTP-priority-correction-preflight-003.json').read_text())
         if r['package']==name)
assert pre['read_only'] and pre['pending'] and pre['owner']=='yeager'
assert pre['source_matches'] and pre['previous_matches']
assert pre['source_sha256']==row['source_sha256']==sha(row['original_short'],row['original_long'])
assert pre['previous_candidate_sha256']==candidate_sha(row)==sha(pre['live_short'],pre['live_long'])
r=dict(row,candidate_short='Django-program med inloggningskrav som standard (login_required, Python 3)',
       candidate_long=pre['live_long'],translation_sha256=candidate_sha(row),
       previous_sha256=candidate_sha(row),review_stage='yeager_local',
       review_note='Compared the default login requirement for all Django views and preserved login_required.',
       advisory_only=True)
validate(r)
assert not issues(r) and not structure_issues(r['original_long'],r['candidate_long'])
write_json(root/'DDTP-stronghold-owner-correction-003.json',[r])
print('Prepared one source-compared correction')
