#!/usr/bin/env python3
"""Index source-compared existing owner revisions from the paced observations."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
NAMES=('libcrypt-urandom-perl','liblingua-preferred-perl','libtext-markdown-perl',
 'libmath-random-isaac-xs-perl','libarray-utils-perl','libclass-load-xs-perl',
 'libmoose-perl','libcyrus-imap-perl','liblocale-currency-format-perl')
def main():
 batch=ROOT/'DDTP-flagged-existing-owner-readbacks-175.json'
 if batch.exists():raise ValueError('Batch exists')
 records,rows=current_submitted_index(ROOT)
 obs=json.loads((ROOT/'DDTP-flagged-live-observations-172.json').read_text())
 result=[];receipts=[]
 for n in NAMES:
  p=obs[n];old=rows[n];prior=records[n]
  assert p['owner']=='yeager' and prior['description_id']
  assert sha(p['short_orig'],p['long_orig'])==old['source_sha256']
  row=dict(old,description_id=prior['description_id'],candidate_short=p['short_trans'],
   candidate_long=p['long_trans'],previous_sha256=candidate_sha(old),
   review_note='Källjämförelse av aktuell svensk text och tekniska identifierare.')
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not issues(row),(n,issues(row))
  assert candidate_sha(row)!=candidate_sha(old)
  result.append(row)
  receipts.append(dict(package=n,status='existing_owner_live_readback',account='yeager',
   owner_after='yeager',description_id=prior['description_id'],source_sha256=row['source_sha256'],
   candidate_sha256=candidate_sha(row),previous_candidate_sha256=candidate_sha(old),timestamp=p['observed_at']))
 batch.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 batch.with_suffix('.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in receipts))
 print(len(result),'observed revisions')
if __name__=='__main__':main()
