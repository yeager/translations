#!/usr/bin/env python3
"""Read current priority DDTSS snapshots without casting votes or editing."""
import json,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
ROOT=Path(__file__).resolve().parent
NAMES=('zlib1g','gvfs','xz-utils','libglx-mesa0','libuv1t64','ipp-usb','libsbc1','switcheroo-control')
def main():
 client=dc.DDTSSClient('sv')
 queue={r['package'] for r in client.get_package_statuses()['pending_review']}
 rows=[]
 for name in NAMES:
  if name not in queue:continue
  time.sleep(10)
  try:
   p=client.get_review_page(name)
   r=dict(package=name,owner=p['owner'],original_short=p['short_orig'],original_long=p['long_orig'],
     candidate_short=p['short_trans'],candidate_long=p['long_trans'],checked_at=time.time())
   r.update(source_sha256=sha(r['original_short'],r['original_long']),
     candidate_sha256=sha(r['candidate_short'],r['candidate_long']))
   rows.append(r)
   print(name,'captured',flush=True)
  except Exception as exc:print(name,type(exc).__name__,flush=True)
  (ROOT/'DDTP-priority-live-snapshots-002.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
