#!/usr/bin/env python3
"""Read prioritized Yeager revisions via Malin's authorized session, without votes."""
import csv,json,sqlite3,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Authorized session unavailable')
 queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
  ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
 db=sqlite3.connect(f'file:{ROOT}/.ddtp-live-review-audit.sqlite3?mode=ro',uri=True)
 excluded={'libuv1t64'}
 out=ROOT/'DDTP-malin-priority-read-003.json'
 if out.exists():raise FileExistsError(out)
 rows=[]
 for name,checked,data in sorted(db.execute('select package,checked,data from audit'),
                                 key=lambda x:(ranks.get(x[0],2**31),x[0])):
  if len(rows)>=8:break
  if (name not in queue or name in excluded or queue[name].get('reviewed_by_you')
      or time.time()-checked>86400):continue
  old=json.loads(data)
  if (old.get('owner')!='yeager' or not old.get('candidate_long')
      or requires_scope_review(old['original_short'],old['original_long'])
      or RISK.search(old['original_short']+' '+old['original_long'])):continue
  time.sleep(10)
  try:
   p=client.get_review_page(name)
   if p['owner']!='yeager':continue
   r=dict(package=name,popcon_rank=ranks.get(name,2**31),owner=p['owner'],
          original_short=p['short_orig'],original_long=p['long_orig'],
          candidate_short=p['short_trans'],candidate_long=p['long_trans'],
          checked_at=time.time(),session='malin',advisory_only=True)
   if requires_scope_review(r['original_short'],r['original_long']) or RISK.search(r['original_short']+' '+r['original_long']):continue
   r.update(source_sha256=sha(r['original_short'],r['original_long']),
            candidate_sha256=sha(r['candidate_short'],r['candidate_long']))
   rows.append(r);out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
   print(name,'read',flush=True)
  except Exception as exc:print(name,'read deferred',type(exc).__name__,flush=True)
 db.close()
if __name__=='__main__':main()
