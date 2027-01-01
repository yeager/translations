#!/usr/bin/env python3
"""Capture the already corrected live Formcard revision without editing it."""
import json,time,hashlib
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_review_corrected import canon
ROOT=Path(__file__).resolve().parent
STEM='DDTP-codex-formcard-observed-003'
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
 page=client.get_review_page('qml6-module-org-kde-kirigamiaddons-formcard')
 records,rows=current_submitted_index(ROOT);old=rows['qml6-module-org-kde-kirigamiaddons-formcard']
 assert page['owner']=='yeager'
 assert canon(page['short_orig'])==canon(old['original_short'])
 assert canon(page['long_orig'])==canon(old['original_long'])
 assert 'formcard' in page['long_trans'] and 'treeview' in page['long_trans']
 r=dict(old,candidate_short=page['short_trans'],candidate_long=page['long_trans'],
        language_checked=True,advisory_only=True)
 source=sha(r['original_short'],r['original_long'])
 assert source==r['source_sha256']
 proof=dict(package=r['package'],source_sha256=source,candidate_sha256=candidate_sha(r),
  previous_candidate_sha256=candidate_sha(old),method='local_assistant_source_comparison',
  note='Observed Swedish preserves the formcard and treeview module identifiers and the QML runtime utilities.')
 for suffix,obj in [('.json',[r]),('-tool-input.json',[r]),('-evidence.json',[proof])]:
  path=ROOT/(STEM+suffix)
  if path.exists():
   if json.loads(path.read_text())!=obj:raise ValueError('Existing snapshot differs')
  else:
   with path.open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
 receipt=dict(package=r['package'],account='yeager',owner_after='yeager',status='observed_live_verified',
  source_sha256=source,candidate_sha256=candidate_sha(r),
  description_id=records[r['package']]['description_id'],timestamp=time.time(),readback_at=time.time())
 append(ROOT/(STEM+'-submissions.jsonl'),receipt)
 print('Observed existing live revision; no write performed')
if __name__=='__main__':main()
