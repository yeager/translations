#!/usr/bin/env python3
"""Capture current Yeager-owned alternatives without making a submission."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent

def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Verified Yeager session required')
 proposals={r['package']:r for r in json.loads((ROOT/'DDTP-pending-source-comparison-101.json').read_text())}
 out=[]; receipts=[]
 for name in ('libkf5wallet5','clamav-freshclam'):
  r=proposals[name]
  time.sleep(8)
  desc,published=verify_description(dict(r,description_id=None),delay=8,with_publication=True)
  time.sleep(8)
  p=client.get_review_page(name)
  assert p['owner']=='yeager'
  assert canon(p['short_orig'])==canon(r['original_short'])
  assert canon(p['long_orig'])==canon(r['original_long'])
  row=dict(r,description_id=desc,candidate_short=p['short_trans'],candidate_long=p['long_trans'],
           live_source_checked=True,verification='existing_owner_live_readback')
  assert sha(row['original_short'],row['original_long'])==row['source_sha256']
  assert candidate_sha(row)==candidate_sha(r)
  assert not structure_issues(row['original_long'],row['candidate_long']) and not issues(row)
  out.append(row)
  receipts.append(dict(package=name,account='yeager',owner_after='yeager',description_id=desc,
    source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    status='existing_owner_live_readback',timestamp=time.time(),published=published))
  print(name,'live owner and source verified',flush=True)
 for name,content in [('DDTP-existing-owner-102.json',json.dumps(out,ensure_ascii=False,indent=2)+'\n'),
   ('DDTP-existing-owner-102.jsonl',''.join(json.dumps(r)+'\n' for r in receipts))]:
  path=ROOT/name
  if path.exists():raise FileExistsError(path)
  path.write_text(content)
if __name__=='__main__':main()
