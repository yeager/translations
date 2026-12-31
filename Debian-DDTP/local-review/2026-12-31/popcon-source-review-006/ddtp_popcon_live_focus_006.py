#!/usr/bin/env python3
"""Snapshot the current highest-ranked pending Swedish descriptions, paced."""
import csv,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
with (root/'.ddtp-current-popcon.tsv').open() as f:
    ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
c=dc.DDTSSClient('sv')
pending=c.get_package_statuses()['pending_review']
names=sorted({r['package'] for r in pending},key=lambda n:(ranks.get(n,2**31),n))[:15]
out=[]; held=[]
for n in names:
    time.sleep(12)
    try:
        p=c.get_review_page(n)
        out.append(dict(package=n,popcon_rank=ranks.get(n),owner=p['owner'],
          original_short=p['short_orig'],original_long=p['long_orig'],
          candidate_short=p['short_trans'],candidate_long=p['long_trans'],
          source_sha256=sha(p['short_orig'],p['long_orig']),checked_at=time.time()))
        print(n,'read',flush=True)
    except Exception as e:
        held.append(dict(package=n,error=type(e).__name__))
        print(n,'deferred',flush=True)
    write_json(root/'DDTP-popcon-live-focus-006.json',out)
    write_json(root/'DDTP-popcon-live-focus-006-held.json',held)
