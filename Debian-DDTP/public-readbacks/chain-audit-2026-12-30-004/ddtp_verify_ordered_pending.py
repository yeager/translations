#!/usr/bin/env python3
"""Read public pages for ordered review chains awaiting exact publication."""
import fcntl,json,time,urllib.request
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha,append
from ddtp_terminal_public_readback import parse_page,classify
ROOT=Path(__file__).resolve().parent

def main():
 with (ROOT/'.ddtp-terminal-public-readback.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
  records,rows=current_submitted_index(ROOT)
  for pending in audit['awaiting_public'][:8]:
   n=pending['package']; r=rows.get(n); record=records.get(n,{})
   if (not r or record.get('description_id')!=pending['description_id']
       or sha(r['original_short'],r['original_long'])!=pending['source_sha256']
       or candidate_sha(r)!=pending['candidate_sha256']):continue
   desc=int(pending['description_id'])
   url=f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv'
   result=dict(pending,url=url,checked_at=time.time())
   try:
    req=urllib.request.Request(url,headers={'User-Agent':'ddtp-sv-verifier/1.0'})
    with urllib.request.urlopen(req,timeout=30) as f:
     source,sv=parse_page(f.read().decode('utf-8','replace'),n,desc)
    result['status']=classify(source,sv,r)
   except (OSError,ValueError) as exc:
    result.update(status='read_deferred',error_type=type(exc).__name__)
   append(ROOT/'DDTP-ordered-pending-public-audit.jsonl',result)
   if result['status']=='verified':
    append(ROOT/'DDTP-terminal-public-readbacks.jsonl',result)
   print(n,result['status'],flush=True)
   time.sleep(15)
if __name__=='__main__':main()
