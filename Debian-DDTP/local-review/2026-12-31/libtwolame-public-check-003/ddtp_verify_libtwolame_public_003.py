#!/usr/bin/env python3
"""Check the exact saved libtwolame revision against public and signed sources."""
import hashlib,json,time
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_queue_review_corrected import public_exact,canon
from ddtp_signed_published_sources import signed_pairs
ROOT=Path(__file__).resolve().parent
def main():
 row=json.loads((ROOT/'DDTP-malin-priority-proposals-003.json').read_text())[0]
 out=dict(package=row['package'],source_sha256=row['source_sha256'],
          candidate_sha256=row['candidate_sha256'],checked_at=time.time())
 try:
  desc,published=verify_description(row,delay=10,with_publication=True)
  out.update(description_id=desc,public_swedish_available=published)
  if published:
   time.sleep(10)
   out['public_exact']=bool(public_exact(row['package'],row['original_short'],row['original_long'],
     row['candidate_short'],row['candidate_long'],description_ids=[desc]))
  else:out['public_exact']=False
 except Exception as exc:out['public_error']=type(exc).__name__
 pairs=signed_pairs()
 match=next((p for p in pairs.values() if
  canon(p['original_short'])==canon(row['original_short']) and
  canon(p['original_long'])==canon(row['original_long'])),None)
 out['signed_exact']=bool(match and canon(match['candidate_short'])==canon(row['candidate_short'])
   and canon(match['candidate_long'])==canon(row['candidate_long']))
 out['release_sha256']=hashlib.sha256((ROOT/'.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
 (ROOT/'DDTP-libtwolame-public-check-003.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:out.get(k) for k in ('public_exact','signed_exact','public_error')}),flush=True)
if __name__=='__main__':main()
