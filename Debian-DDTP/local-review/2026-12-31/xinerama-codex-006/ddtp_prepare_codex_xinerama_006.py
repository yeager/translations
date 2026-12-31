#!/usr/bin/env python3
"""Prepare a correction to distinguish an X display from a monitor."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
root=Path(__file__).resolve().parent
r=json.loads((root/'DDTP-xinerama-public-corrections.json').read_text())[0]
assert r['package']=='libxinerama1'
old=candidate_sha(r)
l=r['candidate_long'].replace('en enda bildskärm','samma X-display')
l=l.replace('bildskärmarnas placering','skärmarnas placering')
assert l!=r['candidate_long']
assert not structure_issues(r['original_long'],l)
r.update(candidate_long=l,previous_sha256=old,language_checked=True,
         review_note='Use X display for the shared display, distinct from its multiple screens.')
r['candidate_sha256']=candidate_sha(r)
proof=dict(package=r['package'],source_sha256=r['source_sha256'],
           previous_candidate_sha256=old,candidate_sha256=r['candidate_sha256'],
           method='local_assistant_source_comparison',note=r['review_note'])
for f,obj in [('DDTP-codex-xinerama-006.json',[r]),('DDTP-codex-xinerama-006-evidence.json',[proof])]:
 (root/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
