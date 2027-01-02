#!/usr/bin/env python3
"""Correct two exact, separately flagged legacy 009 candidates for local review."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-009.json'
REVIEW=ROOT/'malin-independent-legacy-009.json'
EDITS={
 'libio-socket-timeout-perl':('uttaget','socketen'),
 'nvidia-xconfig':('utfasat. drivrutiner','utfasat. Drivrutiner'),
}
NOTES={
 'libio-socket-timeout-perl':'Changed uttaget to socketen for the technical socket; connection and read/write timeout distinction remains unchanged.',
 'nvidia-xconfig':'Capitalized Drivrutiner at the start of the second sentence; all other source details remain unchanged.',
}

def main():
 review=json.loads(REVIEW.read_text())
 from ddtp_bind_model_pending_review import digest as file_digest
 assert review['batch_sha256']==file_digest(SOURCE)
 findings={r['package']:r for r in review['rows']}
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 rows=[]
 for name,(before,after) in EDITS.items():
  old=source[name]
  finding=findings[name]
  assert finding['verdict']=='incorrect' and finding['source_sha256']==old['source_sha256']
  assert finding['candidate_sha256']==candidate_sha(old)
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  assert old['candidate_long'].count(before)==1
  long=old['candidate_long'].replace(before,after,1)
  short=old['candidate_short']
  assert not structure_issues(old['original_long'],long)
  rows.append(dict(old,candidate_long=long,local_short=short,
   structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
   structured_candidate_sha256=sha(short,long),language_checked=True,
   second_pass_checked=False,advisory_only=True,signed_release_sha256=digest(INDEX/'InRelease'),
   previous_candidate_sha256=candidate_sha(old),
   provenance='Exact local correction of independently flagged legacy 009'))
 for name,data in [('DDTP-legacy-009-corrected-001.json',rows),('DDTP-legacy-009-corrected-001-notes.json',NOTES)]:
  with (ROOT/name).open('x') as out:json.dump(data,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(rows),'exact corrections')

if __name__=='__main__':main()
