#!/usr/bin/env python3
"""Read saved revisions via Malin's session and record advisory source comparisons.

This worker never casts DDTSS votes and never records human attestations.
"""
import argparse,fcntl,json,re,time,signal
from pathlib import Path
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_model_account_review import compare
from ddtp_model_http import transient_model_error
from ddtp_package_flags import blocked_revisions, flag
from ddtp_queue_correct_worker import dc,candidate_sha,sha,append
from ddtp_queue_review_corrected import canon
from ddtp_structure_gate import structure_issues
from ddtp_submitted_batch_index import submitted_batch_index

ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def retry_delay(record):
 # Truncated model replies and transient transport failures need a short
 # retry. Other outcomes retain the existing six-hour cooldown.
 error=record.get('error','')
 if record.get('status')=='read_or_model_error' and (transient_model_error(error)
      or error in ('incomplete model response','incomplete segment coverage')):
  return 120
 return 21600

def candidates():
 records,rows=submitted_batch_index(ROOT)
 selected={n:(dict(r,_description_id=records[n].get('description_id')),
              records[n].get('timestamp',0)) for n,r in rows.items()}
 for path in ROOT.glob('DDTP-targeted-live-priority-*.jsonl'):
  if not re.fullmatch(r'DDTP-targeted-live-priority-\d{3}\.jsonl',path.name):continue
  proposals=json.loads(path.with_suffix('.json').read_text())
  by_key={(r['package'],r['source_sha256'],candidate_sha(r)):r for r in proposals}
  for rec in map(json.loads,path.read_text().splitlines()):
   key=(rec.get('package'),rec.get('source_sha256'),rec.get('candidate_sha256'))
   row=by_key.get(key)
   if (rec.get('status')=='saved' and rec.get('owner_after')=='yeager' and row
       and rec.get('timestamp',0)>selected.get(key[0],({},0))[1]):
    selected[key[0]]=(row,rec['timestamp'])
 # Owner corrections with a hash-bound QA report and verified save receipt.
 for path in ROOT.glob('DDTP-*-correction-*.jsonl'):
  match=re.fullmatch(r'(DDTP-[a-z0-9-]+-correction-\d{3})(?:\.corrections)?\.jsonl',path.name)
  if not match:continue
  batch=path.with_name(match.group(1)+'.json')
  report=batch.with_name(batch.stem+'-alla-granskningar.json')
  try:
   import hashlib
   raw=batch.read_bytes();qa=json.loads(report.read_text())
   if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():continue
   proposals={(r['package'],r['source_sha256'],candidate_sha(r)):r for r in json.loads(raw)}
   checks={r['package']:r for r in qa['rows']}
   for rec in map(json.loads,path.read_text().splitlines()):
    key=(rec.get('package'),rec.get('source_sha256'),rec.get('candidate_sha256'))
    row=proposals.get(key);check=checks.get(key[0],{})
    if (rec.get('status')!='saved' or rec.get('owner_after')!='yeager' or not row
        or not check.get('all_five_reports_current') or check.get('lint_errors')
        or check.get('source_sha256')!=key[1] or check.get('candidate_sha256')!=key[2]
        or not rec.get('description_id')):continue
    stamp=rec.get('timestamp',0)
    if stamp>selected.get(key[0],({},0))[1]:
     selected[key[0]]=(dict(row,_description_id=rec['description_id']),stamp)
  except (OSError,ValueError,KeyError,TypeError):
   continue
 blocked=blocked_revisions()
 history={}
 if LOG.exists():
  for rec in map(json.loads,LOG.read_text().splitlines()):
   history[(rec['package'],rec['source_sha256'],rec['candidate_sha256'])]=rec
 # Corrections may not carry a rank. Preserve the current Popcon ordering.
 import csv
 ranks={}
 rank_file=ROOT/'.ddtp-current-popcon.tsv'
 if rank_file.exists():
  with rank_file.open() as handle:
   ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(handle,delimiter='\t')}
 result=[]
 for row,stamp in selected.values():
  if not row.get('popcon_rank'):row=dict(row,popcon_rank=ranks.get(row['package']))
  key=(row['package'],row['source_sha256'],candidate_sha(row))
  prior=history.get(key,{})
  if (key in blocked or prior.get('status') in ('equivalent','needs_check','revision_changed','review_unavailable')
      or time.time()-prior.get('timestamp',0)<retry_delay(prior)
      or sha(row['original_short'],row['original_long'])!=key[1]
      or requires_scope_review(row['original_short'],row['original_long'])
      or RISK.search(row['original_short']+' '+row['original_long'])
      or structure_issues(row['original_long'],row['candidate_long'])):continue
  result.append(row)
 return sorted(result,key=lambda r:(r.get('popcon_rank') or 2147483647,r['package']))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--limit',type=int,default=3)
 p.add_argument('--package',help='Kontrollera ett visst paket ur den verifierade kön')
 a=p.parse_args()
 if not 1<=a.limit<=10:p.error('limit must be 1..10')
 # A targeted check can proceed alongside the batch worker. Both take the
 # same per-revision lock below, so they cannot compare the same revision twice.
 lock_name=('.ddtp-postsave-malin-target-'+a.package+'.lock' if a.package
            else '.ddtp-postsave-malin-compare.lock')
 if a.package and not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*',a.package):
  p.error('Invalid package')
 with (ROOT/lock_name).open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
  client=dc.DDTSSClient('sv')
  rows=candidates()
  if a.package:
   rows=[r for r in rows if r['package']==a.package]
  if not rows:return
  if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
  # A single fresh queue read avoids probing thousands of already published
  # revisions individually. The exact text is still checked on the review page.
  queue={r['package'] for r in client.get_package_statuses()['pending_review']}
  rows=[r for r in rows if r['package'] in queue]
  for row in rows[:a.limit]:
   with (ROOT/('.ddtp-postsave-malin-revision-'+candidate_sha(row)+'.lock')).open('a') as revision_lock:
    try:fcntl.flock(revision_lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:continue
    # Another worker may have finished after candidate selection.
    key=(row['package'],row['source_sha256'],candidate_sha(row))
    if LOG.exists() and any((x.get('package'),x.get('source_sha256'),x.get('candidate_sha256'))==key
        and x.get('status') in ('equivalent','needs_check','revision_changed','review_unavailable')
        for x in map(json.loads,LOG.read_text().splitlines())):continue
    base=dict(package=row['package'],source_sha256=row['source_sha256'],
              candidate_sha256=candidate_sha(row),method='assistant_postsave_source_comparison',
              account_session='malin',timestamp=time.time())
    try:
     page=client.get_review_page(row['package'])
     if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(row['original_short'])
         or canon(page['long_orig'])!=canon(row['original_long'])
         or canon(page['short_trans'])!=canon(row['candidate_short'])
         or canon(page['long_trans'])!=canon(row['candidate_long'])):
      result=dict(base,status='revision_changed')
     else:
      segments=compare(row,'malin')
      verdict='equivalent' if all(s['verdict']=='equivalent' for s in segments) else 'needs_check'
      result=dict(base,status=verdict,segments=segments)
      if verdict=='needs_check':
       flag(row['package'],'manual_hold','Malins lokala efterkontroll kräver språkgranskning',
            row['source_sha256'],candidate_sha(row))
    except dc.DDTSSError as exc:
     if str(exc)==f"Package {row['package']} no longer available for review":
      result=dict(base,status='review_unavailable')
     else:
      result=dict(base,status='read_or_model_error',error=str(exc)[:200])
    except Exception as exc:
     result=dict(base,status='read_or_model_error',error=str(exc)[:200])
    append(LOG,result)
    print(row['package'],result['status'],flush=True)
    if result['status']=='read_or_model_error':
     return
    time.sleep(15)
if __name__=='__main__':main()
