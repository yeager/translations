#!/usr/bin/env python3
"""Record read-only owner-page observations without claiming a submission."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

root=Path(__file__).resolve().parent
notes={
 'libx11-dev':'Header files, Xlib interface, package name and URL compared.',
 'libsm-dev':'Session management and development headers compared.',
 'libxrandr-dev':'RandR display configuration and development headers compared.',
}
records,previous=current_submitted_index(root)
live=json.loads((root/'DDTP-header-live-text-002.json').read_text())
checks={r['package']:r for r in json.loads((root/'DDTP-header-live-recheck-002.json').read_text())}
rows=[];evidence=[]
for page in live:
 name=page['package'];old=previous[name];check=checks[name]
 assert check['owner']=='yeager' and check['source_matches'] and check['read_only']
 assert sha(page['short_orig'],page['long_orig'])==old['source_sha256']
 assert sha(page['short_trans'],page['long_trans'])==check['live_candidate_sha256']
 row=dict(old,candidate_short=page['short_trans'],candidate_long=page['long_trans'],
          review_stage='local_assistant_source_comparison',review_note=notes[name])
 validate(row)
 assert not structure_issues(row['original_long'],row['candidate_long'])
 assert not issues(row)
 rows.append(row)
 evidence.append(dict(package=name,source_sha256=row['source_sha256'],
  candidate_sha256=candidate_sha(row),previous_local_sha256=candidate_sha(old),
  owner_observed='yeager',method='read_only_live_owner_page',note=notes[name],
  checked_at=check['checked_at'],submitted_by_this_check=False,publication_verified=False))
assert set(notes)=={r['package'] for r in rows}
write_json(root/'DDTP-header-live-reconciled-002.json',rows)
write_json(root/'DDTP-header-live-reconciled-002-evidence.json',evidence)
print('Reconciled',len(rows),'live owner pages without writing to DDTSS')
