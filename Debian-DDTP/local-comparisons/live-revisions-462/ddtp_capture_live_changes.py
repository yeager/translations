#!/usr/bin/env python3
"""Capture changed live revisions for local review. Never submit or approve."""
import argparse, csv, json, time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
import ddtp_network_backoff as network
ROOT=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--output',type=Path,required=True)
 ap.add_argument('--limit',type=int,default=5)
 args=ap.parse_args()
 if not 1<=args.limit<=20 or args.output.exists():ap.error('Invalid limit or existing output')
 if network.waiting():print('Network cooldown');return
 records,rows=current_submitted_index(ROOT)
 errors=[json.loads(l) for l in (ROOT/'DDTP-ordered-model-errors.jsonl').read_text().splitlines() if l.strip()]
 names={e['package'] for e in errors if e.get('error')=='Live revision changed'
        and e.get('timestamp',0)>time.time()-86400}
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
  ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/axel'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('axel'):raise RuntimeError('Session unavailable')
 captured=[]
 for name in sorted(names,key=lambda n:(ranks.get(n,2147483647),n))[:args.limit]:
  r=rows.get(name)
  if (not r or requires_scope_review(r['original_short'],r['original_long'])
      or RISK.search(r['original_short']+' '+r['original_long'])):continue
  try:
   p=client.get_review_page(name)
   if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
       or canon(p['long_orig'])!=canon(r['original_long'])):continue
   if (canon(p['short_trans'])==canon(r['candidate_short'])
       and canon(p['long_trans'])==canon(r['candidate_long'])):continue
   captured.append(dict(package=name,source_sha256=r['source_sha256'],
    previous_sha256=candidate_sha(r),description_id=records[name]['description_id'],
    original_short=r['original_short'],original_long=r['original_long'],
    candidate_short=p['short_trans'],candidate_long=p['long_trans'],
    popcon_rank=ranks.get(name,2147483647),advisory_only=True,
    captured_at=time.time(),observed_owner=p['owner']))
   print(name,'captured for review',flush=True)
  except Exception as exc:
   print(name,'deferred',type(exc).__name__,flush=True)
   if network.transport_error(exc):network.record_failure();break
  time.sleep(10)
 with args.output.open('x') as f:json.dump(captured,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Captured',len(captured),flush=True)

if __name__=='__main__':main()
