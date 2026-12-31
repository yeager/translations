#!/usr/bin/env python3
"""Paced read-only live source checks for Ubuntu-derived drafts."""
import json,time,os
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_queue_correct_worker import candidate_sha,sha
ROOT=Path(__file__).parent
OUT=ROOT/'DDTP-ubuntu-live-preflight-046.json'
def main():
 rows=json.loads(OUT.read_text()) if OUT.exists() else []
 done={(r['package'],r['source_sha256'],r['candidate_sha256']) for r in rows if r.get('source_live_exact')}
 batches=[json.loads((ROOT/f'DDTP-ubuntu-proposals-{n}.json').read_text()) for n in ('046',)]
 count=0
 for r in sorted(sum(batches,[]),key=lambda r:r.get('popcon_rank') or 999999):
  key=(r['package'],r['source_sha256'],candidate_sha(r))
  if key in done or any((x['package'],x['source_sha256'],x['candidate_sha256'])==key for x in rows):continue
  assert sha(r['original_short'],r['original_long'])==key[1]
  try:
   desc,published=verify_description(r,delay=10,with_publication=True)
   item=dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
             description_id=desc,source_live_exact=True,swedish_public=published)
  except Exception as exc:
   item=dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
             source_live_exact=False,error=type(exc).__name__)
  item['checked_at']=time.time()
  rows.append(item)
  tmp=OUT.with_suffix('.tmp');tmp.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,OUT)
  count+=1
  print(key[0], 'verified' if item['source_live_exact'] else 'deferred',flush=True)
  if count>=4:break
if __name__=='__main__':main()
