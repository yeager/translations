#!/usr/bin/env python3
"""Read-only live checks for the exact Ubuntu-derived repair proposals."""
import json,time
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_queue_correct_worker import dc
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
def main():
 rows=json.loads((ROOT/'DDTP-ubuntu-equivalent-011.json').read_text())
 queue={r['package'] for r in dc.DDTSSClient('sv').get_package_statuses()['pending_review']}
 results=[]
 for r in rows:
  out=dict(package=r['package'],source_sha256=r['source_sha256'],
           candidate_sha256=r['candidate_sha256'],checked_at=time.time(),
           pending_review=r['package'] in queue)
  try:
   desc,published=verify_description(r,delay=10,with_publication=True)
   out.update(description_id=desc,source_live_exact=True,public_swedish_available=published)
  except Exception as exc:
   out.update(source_live_exact=False,error=type(exc).__name__+': '+str(exc)[:180])
  results.append(out)
  write_json(ROOT/'DDTP-ubuntu-equivalent-live-preflight-011.json',results)
  print(out['package'],out.get('source_live_exact'),out.get('public_swedish_available'),out.get('pending_review'),flush=True)
if __name__=='__main__':main()
