#!/usr/bin/env python3
"""Capture the already corrected live VDPAU revision without editing it."""
import json,time,hashlib
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_review_corrected import canon
ROOT=Path(__file__).resolve().parent
STEM='DDTP-codex-vdpau-observed-002'
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
 page=client.get_review_page('libvdpau1')
 _,rows=current_submitted_index(ROOT);old=rows['libvdpau1']
 assert page['owner']=='yeager'
 assert canon(page['short_orig'])==canon(old['original_short'])
 assert canon(page['long_orig'])==canon(old['original_long'])
 assert 'VDPAU:s omslagsbibliotek och spårningsbibliotek.' in page['long_trans']
 r=dict(old,candidate_short=page['short_trans'],candidate_long=page['long_trans'],
        language_checked=True,advisory_only=True)
 source=sha(r['original_short'],r['original_long'])
 assert source==r['source_sha256']
 proof=dict(package=r['package'],source_sha256=source,candidate_sha256=candidate_sha(r),
  previous_candidate_sha256=candidate_sha(old),method='local_assistant_source_comparison',
  note='Observed Swedish retains the VDPAU API, NVIDIA hardware, Unix platforms, video offload, wrapper and tracing libraries.')
 for suffix,obj in [('.json',[r]),('-tool-input.json',[r]),('-evidence.json',[proof])]:
  with (ROOT/(STEM+suffix)).open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
 receipt=dict(package=r['package'],account='yeager',owner_after='yeager',status='observed_live_verified',
  source_sha256=source,candidate_sha256=candidate_sha(r),
  description_id=old['description_id'],timestamp=time.time(),readback_at=time.time())
 append(ROOT/(STEM+'-submissions.jsonl'),receipt)
 print('Observed existing live revision; no write performed')
if __name__=='__main__':main()
