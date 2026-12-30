#!/usr/bin/env python3
"""Resolve a specific terminology objection against the captured live revision."""
import json,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import sha,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_package_flags import flag
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
def main():
 x=json.loads((ROOT/'DDTP-priority-live-capture-188.json').read_text())[0]
 assert x['package']=='libblkid1' and x['owner']=='yeager'
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)[x['package']]
 for k in ('original_short','original_long','candidate_short','candidate_long'):
  assert canon(x[k])==canon(r[k]),k
 s=r['source_sha256'];c=candidate_sha(r)
 assert sha(r['original_short'],r['original_long'])==s
 note=('Block device ID library means bibliotek för identifiering av blockenheter. '
       'The text preserves blkid, fsck, mount, UUID, labels and logical naming instead of hard-coded device names.')
 log=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
 history=[json.loads(l) for l in log.read_text().splitlines()]
 if not any(z.get('package')==r['package'] and z.get('source_sha256')==s
    and z.get('candidate_sha256')==c and z.get('method')=='assistant_manual_source_comparison'
    and z.get('status')=='equivalent' for z in history):
  append(log,dict(package=r['package'],source_sha256=s,candidate_sha256=c,
   method='assistant_manual_source_comparison',account_session='malin',
   status='equivalent',note=note,timestamp=time.time()))
 flag(r['package'],'source_comparison_resolved',note,s,c)
 write_json(ROOT/'DDTP-blkid-terminology-resolution-188.json',dict(package=r['package'],
   source_sha256=s,candidate_sha256=c,note=note))
 print('Exact revision source comparison recorded')
if __name__=='__main__':main()
