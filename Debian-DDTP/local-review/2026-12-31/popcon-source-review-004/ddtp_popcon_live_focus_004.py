#!/usr/bin/env python3
"""Read highest-priority pending descriptions for local language review."""
import csv,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
NAMES=('libfwupd3','libnma-common','power-profiles-daemon','libcdio-cdda2t64',
       'libcdio-paranoia2t64','libnma-gtk4-0','libportal1','im-config')
def main():
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
  ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
 c=dc.DDTSSClient('sv');out=[];held=[]
 for n in sorted(NAMES,key=lambda n:ranks.get(n,2**31)):
  try:
   p=c.get_review_page(n)
   if p['owner']!='yeager':
    held.append(dict(package=n,reason='Other owner'));continue
   out.append(dict(package=n,popcon_rank=ranks.get(n),owner=p['owner'],
    original_short=p['short_orig'],original_long=p['long_orig'],
    candidate_short=p['short_trans'],candidate_long=p['long_trans'],
    source_sha256=sha(p['short_orig'],p['long_orig']),checked_at=time.time()))
   print(n,'read',flush=True)
  except Exception as exc:
   held.append(dict(package=n,reason=type(exc).__name__));print(n,'deferred',flush=True)
  finally: time.sleep(10)
 write_json(ROOT/'DDTP-popcon-live-focus-004.json',out)
 write_json(ROOT/'DDTP-popcon-live-focus-004-held.json',held)
if __name__=='__main__':main()
