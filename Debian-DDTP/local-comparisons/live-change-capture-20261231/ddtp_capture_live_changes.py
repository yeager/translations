#!/usr/bin/env python3
"""Capture changed live revisions for local review. Never submit or approve."""
import argparse, csv, json, time, sqlite3, fcntl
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
 ap.add_argument('--output',type=Path)
 ap.add_argument('--limit',type=int,default=5)
 args=ap.parse_args()
 if not 1<=args.limit<=20 or (args.output and args.output.exists()):ap.error('Invalid limit or existing output')
 if args.output is None:
  directory=ROOT/'DDTP-live-changes-queue'
  directory.mkdir(exist_ok=True)
  args.output=directory/(str(time.time_ns())+'.json')
 if network.waiting():print('Network cooldown');return
 records,rows=current_submitted_index(ROOT)
 errors=[json.loads(l) for l in (ROOT/'DDTP-ordered-model-errors.jsonl').read_text().splitlines() if l.strip()]
 names={e['package'] for e in errors if e.get('error')=='Live revision changed'
        and e.get('timestamp',0)>time.time()-86400
        and e.get('package') in rows
        and e.get('source_sha256')==rows[e['package']].get('source_sha256')
        and e.get('candidate_sha256')==candidate_sha(rows[e['package']])}
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
  ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/axel'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('axel'):raise RuntimeError('Session unavailable')
 cache=sqlite3.connect(ROOT/'.ddtp-live-change-capture.sqlite3')
 cache.execute('CREATE TABLE IF NOT EXISTS checks (package TEXT, source TEXT, candidate TEXT, checked REAL, status TEXT, PRIMARY KEY(package,source,candidate))')
 captured=[]; checked=[]
 def due(name):
  r=rows[name]
  last=cache.execute('SELECT checked,status FROM checks WHERE package=? AND source=? AND candidate=?',
                     (name,r['source_sha256'],candidate_sha(r))).fetchone()
  return not last or time.time()-last[0] >= {'captured':86400,'unchanged':3600,'deferred':900}.get(last[1],900)
 for name in [n for n in sorted(names,key=lambda n:(ranks.get(n,2147483647),n)) if due(n)][:args.limit]:
  r=rows.get(name)
  if (not r or requires_scope_review(r['original_short'],r['original_long'])
      or RISK.search(r['original_short']+' '+r['original_long'])):continue
  try:
   p=client.get_review_page(name)
   key=(name,r['source_sha256'],candidate_sha(r))
   if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
       or canon(p['long_orig'])!=canon(r['original_long'])):
    checked.append((*key,time.time(),'deferred'))
    time.sleep(10);continue
   if (canon(p['short_trans'])==canon(r['candidate_short'])
       and canon(p['long_trans'])==canon(r['candidate_long'])):
    checked.append((*key,time.time(),'unchanged'))
    time.sleep(10);continue
   captured.append(dict(package=name,source_sha256=r['source_sha256'],
    previous_sha256=candidate_sha(r),description_id=records[name]['description_id'],
    original_short=r['original_short'],original_long=r['original_long'],
    candidate_short=p['short_trans'],candidate_long=p['long_trans'],
    popcon_rank=ranks.get(name,2147483647),advisory_only=True,
    captured_at=time.time(),observed_owner=p['owner']))
   checked.append((*key,time.time(),'captured'))
   print(name,'captured for review',flush=True)
  except Exception as exc:
   checked.append((name,r['source_sha256'],candidate_sha(r),time.time(),'deferred'))
   print(name,'deferred',type(exc).__name__,flush=True)
   if network.transport_error(exc):network.record_failure();break
  time.sleep(10)
 with args.output.open('x') as f:json.dump(captured,f,ensure_ascii=False,indent=2);f.write('\n')
 with cache:
  cache.executemany('INSERT OR REPLACE INTO checks VALUES (?,?,?,?,?)',checked)
 cache.close()
 print('Captured',len(captured),flush=True)

if __name__=='__main__':
 with (ROOT/'.ddtp-live-change-capture.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:raise SystemExit(0)
  main()
