#!/usr/bin/env python3
"""Bind observed current Perl owner revisions to their source and prior records."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
def main():
 batch=ROOT/'DDTP-perl-existing-owner-readbacks-170.json'
 if batch.exists():raise ValueError('Batch exists')
 records,rows=current_submitted_index(ROOT)
 observations=json.loads((ROOT/'DDTP-perl-live-observations-169.json').read_text())
 timestamp=(ROOT/'DDTP-perl-live-observations-169.json').stat().st_mtime
 output=[];receipts=[]
 for name,p in observations.items():
  old=rows[name];prior=records[name]
  assert p['owner']=='yeager' and prior['description_id']
  assert sha(p['short_orig'],p['long_orig'])==old['source_sha256']
  row=dict(old,description_id=prior['description_id'],candidate_short=p['short_trans'],
           candidate_long=p['long_trans'],previous_sha256=candidate_sha(old),
           review_note='Källjämförelse av Perl-namn, funktion och facktermer.')
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not issues(row),(name,issues(row))
  if candidate_sha(row)==candidate_sha(old):continue
  output.append(row)
  receipts.append(dict(package=name,status='existing_owner_live_readback',account='yeager',
   owner_after='yeager',description_id=prior['description_id'],source_sha256=row['source_sha256'],
   candidate_sha256=candidate_sha(row),previous_candidate_sha256=candidate_sha(old),timestamp=timestamp))
 batch.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
 batch.with_suffix('.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in receipts))
 print(len(output),'observed revisions')
if __name__=='__main__':main()
