#!/usr/bin/env python3
"""Source-compared corrections for common compression and database libraries."""
import fcntl
import json
import textwrap
import time
from ddtp_workbench_semantic_stage import ROOT, LOG, complete_records, stage, source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_submitted_revisions import current_submitted_index

TEXT = {
 'conntrackd': ('Bakgrundstjänst för anslutningsspårning', [
  'Conntrackd kan replikera statusen för anslutningar som för närvarande behandlas av en tillståndsbevarande brandvägg baserad på Linux. Conntrackd kan också köras som statistiktjänst.'],
  'Compared connection status replication and the statistics daemon role.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as stage_lock, \
      (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit_lock:
  fcntl.flock(stage_lock, fcntl.LOCK_EX)
  fcntl.flock(submit_lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  originals={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-572.json').read_text())}
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   if name in receipts:
    print(name,'already submitted; correction requires live reconciliation')
    continue
   old=originals[name]
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for row,_ in selected:
   old=originals[row['package']]
   flag(row['package'],'manual_hold','Superseded by source-compared grammar and terminology correction',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
