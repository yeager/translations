#!/usr/bin/env python3
"""Compare and review live revisions in account order using the local model."""
import argparse, csv, fcntl, json, os, time
from contextlib import nullcontext
from pathlib import Path
import ddtp_network_backoff as network
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import canon, count, queue_item, review_one
from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_account_language_pass import EVIDENCE, load_passes, account_pass
from ddtp_model_account_review import compare, compare_group_resilient, comparison_groups, MODEL
from ddtp_write_gate import documented_additional_assistant_review
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_package_flags import blocked_revisions, flag
from ddtp_review_priority import correction_keys, priority
from ddtp_worker_heartbeat import job_heartbeat
from ddtp_comparison_locks import comparison_group_lock

ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-assistent-ordered-reviews-001.jsonl'

def account_lock_path(root, account, phase):
 # Comparisons never write to DDTSS. Keep apply serialized per account while
 # allowing it to drain completed comparisons during a long inference run.
 suffix='-compare' if phase=='compare' else ''
 return root/f'.ddtp-ordered-model-{account}{suffix}.lock'

def unavailable_attempts(history, now=None, retry_seconds=3600):
 """Never replay a possible POST. Only explicit preflight failures can expire."""
 now=time.time() if now is None else now
 blocked=set()
 from ddtp_package_flags import PATH as flags_path
 resolved={}
 if flags_path.exists():
  for line in flags_path.read_text().splitlines():
   try: flag_row=json.loads(line)
   except ValueError: continue
   if flag_row.get('stage')=='source_comparison_resolved':
    fk=tuple(flag_row.get(k) for k in ('package','source_sha256','candidate_sha256'))
    resolved[fk]=flag_row.get('timestamp',0)
 for row in history:
  key=tuple(row.get(k) for k in ('package','source_sha256','candidate_sha256','account'))
  if row.get('status')=='preflight_deferred':
   # Older gate versions could not see validated historical receipts. No
   # POST was started for this explicit preflight rejection. The current
   # receipt, comparison and live checks must all pass again before writing.
   if row.get('error')=='Previous ordered review receipt required before comparison':
    continue
   if ('Revision is held for review' in row.get('error','')
       and resolved.get(key[:3],0)>row.get('timestamp',float('inf'))):
    continue
   # Retry an old formatting rejection after the prose checker changed.
   if (row.get('format_check_version', 0)<2
       and row.get('error','').endswith(': current DDTSS revision differs')):
    continue
   if now-row.get('timestamp',0)<retry_seconds: blocked.add(key)
  else:
   blocked.add(key)
 return blocked

def read(path):
 if not path.exists():return []
 return [json.loads(x) for x in path.read_text().splitlines(keepends=True)
         if x.strip() and x.endswith('\n')]

def review_history(root):
 """Include validated historical receipts as well as current observations."""
 from ddtp_observed_pending import observed_reviews
 from ddtp_verified_completion import receipts
 return (read(root/'DDTP-documented-malin-reviews.jsonl')
         + read(root/'DDTP-assistent-ordered-reviews-001.jsonl')
         + list(receipts(root)) + list(observed_reviews(root)))

def previous_review_times(reviews, account):
 previous='malin' if account=='axel' else 'axel'
 before=0 if previous=='malin' else 1
 times={}
 for r in reviews:
  observed = (r.get('verified_existing_review') is True
              and type(r.get('observed_review_count')) is int
              and r['observed_review_count'] >= before+1)
  receipt = (r.get('review_count_before')==before and r.get('review_count_after')==before+1)
  if (r.get('account')!=previous or r.get('status')!='reviewed'
      or r.get('owner')!='yeager' or not (observed or receipt)):
   continue
  key=tuple(r.get(k) for k in ('package','source_sha256','candidate_sha256'))
  stamp=r.get('timestamp')
  if all(key) and isinstance(stamp,(int,float)):
   times[key]=max(times.get(key,0),stamp)
 return times

def previous_time(reviews, key, account):
 return previous_review_times(reviews,account).get(key)

def phase_ready(phase, previous_review_time, current_count, expected_count):
 """Local comparisons can run ahead. Live applications still require ordered receipts."""
 if phase=='compare':return True
 if phase=='apply':return bool(previous_review_time and current_count==expected_count)
 raise ValueError('Unknown phase')

def comparison_prerequisite(account, previous_review_time, current_count, expected_count):
 """Avoid repeating an ordered comparison after its prerequisite arrives."""
 return account == 'malin' or bool(previous_review_time and current_count == expected_count)

def deferred_comparisons(errors, account, now):
 """A changed live revision is shared across accounts; model errors are not."""
 return {(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
         for r in errors
         if 0 <= now-r.get('timestamp',0) < 3600
         and (r.get('account')==account or r.get('error')=='Live revision changed')
         and (r.get('chunk_version')==1 or 'context exceeded' not in r.get('error',''))}


def locally_ready_for_apply(name, row, account, previous_times, passes, blocked, attempted):
 """A local prefilter only. Live queue, text and receipts are still checked."""
 key=(name,row['source_sha256'],candidate_sha(row))
 prev=previous_times.get(key)
 if not prev or key in blocked or (*key,account) in attempted:
  return False
 decision=account_pass(passes,account,row,key[2])
 return bool(decision and decision.get('compared_at',0)>=prev
             and decision.get('method') in
             ('assistant_separate_source_comparison','local_model_source_comparison'))


def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--account',choices=('malin','axel','alma'),required=True)
 ap.add_argument('--package',help='Restrict to one exact package and wait for its account worker lock')
 ap.add_argument('--limit',type=int,default=3)
 ap.add_argument('--phase',choices=('compare','apply'),required=True)
 args=ap.parse_args()
 fast_ordered = os.environ.get('DDTP_FAST_ORDERED_REVIEW') == '1' and args.account in ('axel','alma')
 if not 1<=args.limit<=20: ap.error('limit must be 1..20')
 if args.account=='malin' and args.phase!='compare': ap.error('Malin local comparisons are read-only')
 if network.waiting(): print('DDTSS transport cooldown');return
 lock_context=(nullcontext(None) if args.package and args.phase=='compare'
               else account_lock_path(ROOT,args.account,args.phase).open('a'))
 with lock_context as lock:
  if lock is not None:
   try: fcntl.flock(lock,fcntl.LOCK_EX if args.package else fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError: print('Account worker already running');return
  records,rows=current_submitted_index(ROOT)
  reviews=review_history(ROOT)
  previous_times={} if args.account=='malin' else previous_review_times(reviews,args.account)
  passes=load_passes(); blocked=blocked_revisions()
  history=read(LOG)
  errors=read(ROOT/'DDTP-ordered-model-errors.jsonl')
  deferred=deferred_comparisons(errors,args.account,time.time())
  attempted=unavailable_attempts(history)
  if args.phase=='apply':
   # Skip the full live queue read if no local revision can pass the gates.
   rows={n:r for n,r in rows.items() if (not args.package or n==args.package)
         and locally_ready_for_apply(n,r,args.account,previous_times,passes,blocked,attempted)}
   if not rows:
    print('No locally ready ordered comparisons');return
  rows=review_quality_rows(ROOT,rows)
  if not rows:
   print('No current five-tool QA candidates');return
  with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
   ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
  dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{args.account}'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in(args.account): raise RuntimeError('Account unavailable')
  queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
  expected={'malin':0,'axel':1,'alma':2}[args.account]
  corrections=correction_keys()
  jobs=[]
  for n,r in rows.items():
   if args.package and n!=args.package: continue
   key=(n,r['source_sha256'],candidate_sha(r))
   q=queue.get(n); prev=previous_times.get(key)
   if (not q or q['reviewed_by_you']
       or not phase_ready(args.phase,prev,count(q['note']),expected)
       or (args.phase=='compare' and not comparison_prerequisite(args.account,prev,count(q['note']),expected))
       or (args.phase=='compare' and key in deferred)
       or (*key,args.account) in attempted or key in blocked
       or sha(r['original_short'],r['original_long'])!=key[1]
       or requires_scope_review(r['original_short'],r['original_long'])
       or RISK.search(r['original_short']+' '+r['original_long'])
       or structure_issues(r['original_long'],r['candidate_long'])): continue
   decision=account_pass(passes,args.account,r,key[2])
   valid=bool(decision and (not prev or decision.get('compared_at',0)>=prev) and
              decision.get('method') in ('assistant_separate_source_comparison','local_model_source_comparison'))
   if args.phase=='apply' and not valid: continue
   if args.phase=='compare' and valid: continue
   jobs.append((priority(n,r,ranks,corrections),n,r,prev))
  selected=sorted(jobs)[:args.limit]
  if args.phase=='compare':
   # Group only locally checked, exact live revisions. Evidence remains per package.
   eligible=[]
   for rank,n,r,prev in selected:
    try:
     # The initial queue snapshot selects comparisons only. Apply rechecks
     # the live count immediately before writing.
     page=client.get_review_page(n)
     if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
         or canon(page['long_orig'])!=canon(r['original_long'])
         or canon(page['short_trans'])!=canon(r['candidate_short'])
         or canon(page['long_trans'])!=canon(r['candidate_long'])):
      raise ValueError('Live revision changed')
     # Reuse an independently verified, exact signed-draft review only after
     # the live owner and both languages have been checked above.
     from ddtp_bound_account_comparison import signed_review_pass
     decision=signed_review_pass(ROOT,r,args.account)
     if decision:
      with EVIDENCE.open('a') as evidence:
       fcntl.flock(evidence,fcntl.LOCK_EX)
       evidence.write(json.dumps(decision,ensure_ascii=False)+'\n')
       evidence.flush()
      print(n,'bound local comparison verified against live text',flush=True)
      continue
     eligible.append((rank,(args.account,n,r['source_sha256'],candidate_sha(r)),r))
    except Exception as exc:
     append(ROOT/'DDTP-ordered-model-errors.jsonl',dict(package=n,account=args.account,
      source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
      error=str(exc)[:200],timestamp=time.time()))
     print(n,'deferred',str(exc)[:160],flush=True)
     if network.transport_error(exc): network.record_failure();return
   group_limits = dict(max_rows=5, max_chars=6000)
   for group in comparison_groups(eligible, **group_limits):
    with comparison_group_lock(group,args.account,wait=bool(args.package)) as locked:
     fresh_passes=load_passes()
     previous={(n,r['source_sha256'],candidate_sha(r)):prev for _,n,r,prev in selected}
     group=[job for job in locked if not (
       (decision:=account_pass(fresh_passes,args.account,job[2],job[1][3]))
       and (not previous[job[1][1:]] or decision.get('compared_at',0)>=previous[job[1][1:]]))]
     if not group:continue
     try:
      with job_heartbeat([key[1] for _,key,_ in group],'compare_'+args.account,args.account):
       results,errors=compare_group_resilient(group)
      for key,error in errors.items():
       append(ROOT/'DDTP-ordered-model-errors.jsonl',dict(package=key[1],account=key[0],
        source_sha256=key[2],candidate_sha256=key[3],error=error,chunk_version=1,timestamp=time.time()))
       print(key[1],'comparison deferred',error,flush=True)
      for _,key,r in group:
       if key in errors:continue
       _,n,source,candidate=key
       parts=results[key]
       if not all(p['verdict']=='equivalent' for p in parts):
        append(ROOT/'DDTP-ordered-model-findings.jsonl',dict(
         package=n,source_sha256=source,candidate_sha256=candidate,
         account=args.account,segments=parts,timestamp=time.time()))
        flag(n,'manual_hold',args.account+': model comparison uncertain or incorrect',source,candidate)
        print(n,'held for review',flush=True)
        continue
       record=dict(package=n,account=args.account,source_sha256=source,candidate_sha256=candidate,
                   method='local_model_source_comparison',model=MODEL,status='passed',
                   segments=parts,compared_at=time.time(),
                   note='Separat källjämförelse med lokal språkmodell på uppdrag.')
       with EVIDENCE.open('a') as evidence:
        fcntl.flock(evidence,fcntl.LOCK_EX)
        evidence.write(json.dumps(record,ensure_ascii=False)+'\n')
        evidence.flush()
       print(n,'model comparison passed',flush=True)
     except (OSError,ValueError,KeyError,TypeError) as exc:
      print('Grouped comparison deferred',str(exc)[:160],flush=True)
      if isinstance(exc,OSError): return
   return
  for _,n,r,prev in selected:
   with job_heartbeat([n],'review_'+args.account,args.account):
    source=r['source_sha256']; candidate=candidate_sha(r)
    key=dict(package=n,account=args.account,source_sha256=source,candidate_sha256=candidate)
    post_started=False
    try:
     page=client.get_review_page(n)
     if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
         or canon(page['long_orig'])!=canon(r['original_long'])
         or canon(page['short_trans'])!=canon(r['candidate_short'])
         or canon(page['long_trans'])!=canon(r['candidate_long'])):
      raise ValueError('Live revision changed')
     if args.phase=='compare':
      try: segments=compare(r,args.account)
      except (OSError,ValueError,KeyError,TypeError) as exc:
       append(ROOT/'DDTP-ordered-model-errors.jsonl',dict(key,error=str(exc)[:200],timestamp=time.time()))
       print(n,'local model deferred',str(exc)[:120],flush=True)
       return
      if not all(s['verdict']=='equivalent' for s in segments):
       flag(n,'manual_hold',args.account+': model comparison uncertain or incorrect',source,candidate)
       print(n,'held for review',flush=True)
      else:
       with EVIDENCE.open('a') as evidence:
        fcntl.flock(evidence,fcntl.LOCK_EX)
        evidence.write(json.dumps(dict(key,method='local_model_source_comparison',model=MODEL,
                           status='passed',segments=segments,compared_at=time.time(),
                           note='Lokalt modellpass efter föregående granskningskvitto.'),ensure_ascii=False)+'\n')
        evidence.flush()
       print(n,'model comparison passed',flush=True)
     else:
      def before_post():
       nonlocal post_started
       if not fast_ordered:
        q=queue_item(client,n)
        if not q or q['reviewed_by_you'] or count(q['note'])!=expected:
         raise ValueError('Live review count changed')
       append(LOG,dict(key,status='attempt_started',timestamp=time.time()))
       post_started=True
      decision=account_pass(load_passes(),args.account,r,candidate)
      if not decision: raise ValueError('Comparison evidence changed')
      method=decision['method']
      comment=('Separat källjämförelse med språkassistent på uppdrag.'
               if method=='assistant_separate_source_comparison'
               else 'Separat källjämförelse med lokal språkmodell på uppdrag.')
      with documented_additional_assistant_review(n,args.account,source,candidate,item=r):
       started=time.monotonic()
       result=review_one(client,args.account,r,r,expected_owner='yeager',
                 description_ids=[records[n]['description_id']],before_post=before_post,
                 queue_snapshot=queue.get(n), fast_ordered=fast_ordered,
                 review_comment=comment)
       if fast_ordered:
        result['elapsed_seconds']=round(time.monotonic()-started,3)
      append(LOG,dict(key,**result,review_method=method,
                      review_note=comment,timestamp=time.time()))
      print(n,result['status'],flush=True)
    except Exception as exc:
     if args.phase=='apply':
      if 'absent from queue, public text not exact' in str(exc):
       flag(n,'publication_check','Review queue absent and public text not yet verified',source,candidate)
      append(LOG,dict(key,status='needs_check' if post_started else 'preflight_deferred',
                      error=str(exc)[:200],format_check_version=2,timestamp=time.time()))
     else:
      append(ROOT/'DDTP-ordered-model-errors.jsonl',dict(key,error=str(exc)[:200],timestamp=time.time()))
     print(n,'deferred',str(exc)[:160],flush=True)
     if network.transport_error(exc):
      network.record_failure();return
   # POSTs remain serialized and paced by the shared write gate.
   time.sleep(3.75)
if __name__=='__main__':main()
