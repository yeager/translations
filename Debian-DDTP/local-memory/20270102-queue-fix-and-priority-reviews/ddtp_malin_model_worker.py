#!/usr/bin/env python3
"""Compare live Swedish revisions locally, then record Malin's authorized DDTSS review."""
import argparse, csv, fcntl, json, time, hashlib
from contextlib import contextmanager
from pathlib import Path
import ddtp_network_backoff as network
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import canon, count, queue_item, review_one
from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_model_account_review import compare, compare_group, comparison_groups, MODEL
from ddtp_live_semantic_review import complete_equivalent
from ddtp_write_gate import (documented_assistant_review, documented_comparison_valid,
                             documented_model_comparison_valid)
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_package_flags import blocked_revisions, flag
from ddtp_review_priority import correction_keys, priority
from ddtp_worker_heartbeat import job_heartbeat

ROOT=Path(__file__).resolve().parent
CHECKS=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
REVIEWS=ROOT/'DDTP-documented-malin-reviews.jsonl'
def read(path):
 return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []
@contextmanager
def package_review_lock(name, wait=False):
    """Serialize reviews of one package without blocking unrelated packages."""
    key=hashlib.sha256(name.encode()).hexdigest()
    with (ROOT/('.ddtp-malin-package-'+key+'.lock')).open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
        except BlockingIOError:
            yield False
            return
        try:
            yield True
        finally:
            fcntl.flock(lock,fcntl.LOCK_UN)

def select_available(jobs, limit, targeted=False):
    """Skip packages held by other workers before grouping model requests."""
    selected=[]
    for job in sorted(jobs):
        if targeted:
            selected.append(job)
        else:
            with package_review_lock(job[1]) as available:
                if available:
                    selected.append(job)
        if len(selected) >= limit:
            break
    return selected

def attempted_revisions(history, now=None, retry_seconds=3600):
 """Retry pre-post failures after cooldown; never repeat an uncertain post."""
 now=time.time() if now is None else now
 grouped={}
 for row in history:
  key=(row.get('package'),row.get('source_sha256'),row.get('candidate_sha256'))
  grouped.setdefault(key,[]).append(row)
 return {key for key,rows in grouped.items()
         if any(r.get('status') in ('attempt_started','reviewed') for r in rows)
         or any(now-r.get('timestamp',0)<retry_seconds for r in rows)}

def selection_superseded(root, name, source, candidate, description_id):
 """Recheck a startup snapshot after a live mismatch, before recording a hold."""
 records,rows=current_submitted_index(root)
 row=rows.get(name)
 return (row is None or row.get('source_sha256')!=source
         or candidate_sha(row)!=candidate
         or records.get(name,{}).get('description_id')!=description_id)

def read_package_list(path):
 """Read a bounded list of exact Debian package names, one per line."""
 import re
 names=[line.strip() for line in Path(path).read_text().splitlines() if line.strip()]
 if not 1<=len(names)<=20 or len(set(names))!=len(names):
  raise ValueError('Package list must contain 1 to 20 unique names')
 if any(not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*',name) for name in names):
  raise ValueError('Invalid Debian package name')
 return set(names)

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 selection=ap.add_mutually_exclusive_group()
 selection.add_argument('--package',help='Restrict to one exact package and wait for its account worker lock')
 selection.add_argument('--packages-file',type=Path,help='Restrict to at most 20 exact package names, one per line')
 ap.add_argument('--limit',type=int,default=3)
 ap.add_argument('--stats',action='store_true')
 args=ap.parse_args()
 if not 1<=args.limit<=20: ap.error('limit must be 1..20')
 try: allowed=read_package_list(args.packages_file) if args.packages_file else None
 except (OSError,ValueError) as exc: ap.error(str(exc))
 if network.waiting(): print('DDTSS transport cooldown');return
 with (ROOT/'.ddtp-malin-model-worker.lock').open('a') as lock:
  # Bulk workers serialize with one another. Targeted work only locks its
  # package, so a long model request cannot stall the entire review queue.
  if not args.package and allowed is None:
   try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError: return
  records,rows=current_submitted_index(ROOT)
  rows=review_quality_rows(ROOT,rows)
  previous=read(REVIEWS)
  attempted=attempted_revisions(previous)
  checks=read(CHECKS)
  checked={}
  for check in checks:
   key=(check.get('package'),check.get('source_sha256'),check.get('candidate_sha256'))
   checked.setdefault(key,[]).append(check)
  blocked=blocked_revisions()
  with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
   ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('malin'): raise RuntimeError('Malin session unavailable')
  queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
  corrections=correction_keys()
  jobs=[]
  for n,r in rows.items():
   if args.package and n!=args.package: continue
   if allowed is not None and n not in allowed: continue
   key=(n,r['source_sha256'],candidate_sha(r)); q=queue.get(n)
   if (not q or q['reviewed_by_you'] or count(q['note'])!=0 or key in attempted
       or key in blocked or sha(r['original_short'],r['original_long'])!=key[1]
       or requires_scope_review(r['original_short'],r['original_long'])
       or RISK.search(r['original_short']+' '+r['original_long'])
       or structure_issues(r['original_long'],r['candidate_long'])): continue
   history=checked.get(key,[])
   latest=max(history,key=lambda x:x.get('timestamp',0),default={})
   if latest.get('status')=='needs_check': continue
   jobs.append((priority(n,r,ranks,corrections),n,r))
  print('Eligible live Malin revisions',len(jobs),flush=True)
  if args.stats: return
  selected=select_available(jobs,args.limit,bool(args.package))
  # Compare exact local revisions together. Live identity is checked again
  # below before any comparison is recorded or any review is submitted.
  from ddtp_bound_account_comparison import signed_review_pass
  bound={n:signed_review_pass(ROOT,r,'malin') for _,n,r in selected}
  pending=[]
  for rank,n,r in selected:
   if bound[n]:
    continue
   key=(n,r['source_sha256'],candidate_sha(r))
   fresh=[x for x in checked.get(key,[]) if x.get('timestamp',0)>=records[n].get('timestamp',float('inf'))]
   if not (documented_comparison_valid(fresh,'malin') or documented_model_comparison_valid(fresh,'malin',r)):
    pending.append((rank,('malin',*key),r))
  groups={key:group for group in comparison_groups(pending) for _,key,_ in group}
  comparisons={}
  attempted_groups=set()
  def comparison_for(n,source,candidate):
   key=('malin',n,source,candidate)
   if key in comparisons:
    return comparisons[key]
   group=groups.get(key)
   if group:
    group_key=group[0][1]
    if group_key not in attempted_groups:
     attempted_groups.add(group_key)
     try: comparisons.update(compare_group(group))
     except (ValueError,KeyError,TypeError):
      # Malformed results use the per-package comparison path.
      pass
   return comparisons.get(key)
  for _,n,r in selected:
   pause = 7.5
   # Model inference can wait behind other reviews. Do not reserve the
   # package while waiting; the live revision and receipts are checked again
   # under the package lock before any POST.
   precomputed=None
   if ('malin',n,r['source_sha256'],candidate_sha(r)) in groups:
    try:
     precomputed=comparison_for(n,r['source_sha256'],candidate_sha(r))
    except OSError as exc:
     print(n,'local model transport deferred',str(exc)[:120],flush=True);return
   with package_review_lock(n,wait=bool(args.package)) as acquired:
    if not acquired: continue
    revision=(n,r['source_sha256'],candidate_sha(r))
    # Recheck under the package lock with the same retry rules used at selection.
    # A historical preflight denial is not an attempted POST.
    if revision in attempted_revisions(read(REVIEWS)):
     continue
    with job_heartbeat([n],'review_malin','malin'):
     source=r['source_sha256']; candidate=candidate_sha(r)
     key=dict(package=n,account='malin',source_sha256=source,candidate_sha256=candidate)
     try:
      page=client.get_review_page(n)
      if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
          or canon(page['long_orig'])!=canon(r['original_long'])
          or canon(page['short_trans'])!=canon(r['candidate_short'])
          or canon(page['long_trans'])!=canon(r['candidate_long'])):
       if selection_superseded(ROOT,n,source,candidate,records[n]['description_id']):
        print(n,'superseded local selection; deferred',flush=True)
        continue
       raise ValueError('Live revision changed')
      history=checked.get((n,source,candidate),[])
      fresh=[x for x in history if x.get('timestamp',0)>=records[n].get('timestamp',float('inf'))]
      manual=bool(documented_comparison_valid(fresh,'malin'))
      model=bool(documented_model_comparison_valid(fresh,'malin',r))
      if not (manual or model) and bound.get(n):
       # The live owner and both languages were checked immediately above.
       # Preserve the independently reviewed local report and its hash.
       proof=bound[n]
       append(CHECKS,dict(key,method='assistant_manual_source_comparison',
                          account_session='malin',status='equivalent',
                          review_report=proof['review_report'],review_sha256=proof['review_sha256'],
                          note=proof['note'],timestamp=time.time()))
       manual=True
      if not (manual or model):
       try: parts=precomputed or compare(r,'malin')
       except OSError as exc:
        print(n,'local model transport deferred',str(exc)[:120],flush=True);return
       except (ValueError,KeyError,TypeError) as exc:
        flag(n,'manual_hold','Incomplete local comparison: '+str(exc),source,candidate)
        append(CHECKS,dict(key,method='local_model_source_comparison',
                           account_session='malin',status='needs_check',
                           error=str(exc)[:200],timestamp=time.time()))
        print(n,'held for review',str(exc)[:120],flush=True);time.sleep(7.5);continue
       if not complete_equivalent(r,parts):
        flag(n,'manual_hold','Malin local model comparison needs review',source,candidate)
        append(CHECKS,dict(key,method='local_model_source_comparison',account_session='malin',
                           status='needs_check',segments=parts,timestamp=time.time()))
        print(n,'held for review',flush=True);time.sleep(7.5);continue
       append(CHECKS,dict(key,method='local_model_source_comparison',account_session='malin',
                          model=MODEL,status='passed',segments=parts,timestamp=time.time(),
                          note='Separat källjämförelse med lokal språkmodell på uppdrag.'))
       model=True
      method='assistant_source_check' if manual else 'local_model_source_comparison'
      def before_post():
       # review_one rechecks the exact form and reviewer names under the
       # shared write gate, falling back to the full queue when needed.
       append(REVIEWS,dict(key,review_method=method,
                           status='attempt_started',timestamp=time.time()))
      with documented_assistant_review(n,'malin',source,candidate,item=r):
       result=review_one(client,'malin',r,r,expected_owner='yeager',
                         description_ids=[records[n]['description_id']],before_post=before_post,fast_ordered=True,
                         queue_snapshot=queue.get(n), review_comment=('Separat källjämförelse utförd av assistent på uppdrag.' if manual
                                         else 'Separat källjämförelse med lokal språkmodell på uppdrag.'))
      append(REVIEWS,dict(key,**result,review_method=method,
                          timestamp=time.time()))
      print(n,result['status'],flush=True)
      if result['status'] == 'reviewed': pause = 3.75
     except Exception as exc:
      append(REVIEWS,dict(key,review_method='local_model_source_comparison',
                          status='needs_check',error=str(exc)[:200],timestamp=time.time()))
      print(n,'deferred',str(exc)[:160],flush=True)
      if network.transport_error(exc): network.record_failure();return
    time.sleep(pause)
if __name__=='__main__':main()
