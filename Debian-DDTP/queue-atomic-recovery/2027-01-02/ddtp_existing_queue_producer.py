#!/usr/bin/env python3
"""Read-only capture of unindexed owner revisions for the model-gated reviewers."""
import argparse,csv,fcntl,hashlib,json,os,re,subprocess,sys,tempfile,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_current_description_index import package_index
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues as surface_issues
from ddtp_package_flags import blocked_revisions
from ddtp_verify_owner_description_md5 import matching_signed_description

ROOT=Path(__file__).resolve().parent

def eligible(row, indexed, blocked, current):
 n=row['package'];s=row['source_sha256'];c=candidate_sha(row)
 if row.get('owner')!='yeager' or len(current.get(n,set()))!=1:return False
 if (n,s,c) in blocked or (n in indexed and indexed[n].get('source_sha256')==s
                            and indexed[n].get('candidate_sha256')==c):return False
 if requires_scope_review(row['original_short'],row['original_long']):return False
 if RISK.search(row['original_short']+' '+row['original_long']):return False
 return not (structure_issues(row['original_long'],row['candidate_long']) or surface_issues(row))

def write_new(path,value):
 # Publish complete evidence atomically without overwriting existing files.
 with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=path.parent,delete=False) as f:
  temporary=Path(f.name)
  try:
   json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')
   f.flush();os.fsync(f.fileno())
  except BaseException:
   temporary.unlink(missing_ok=True)
   raise
 try:
  os.link(temporary,path)
 finally:
  temporary.unlink(missing_ok=True)

def recent_packages(audits, root, now):
 """Retry failed capture or read attempts sooner than successful observations."""
 result=set()
 for path in audits:
  if now-path.stat().st_mtime>=86400:continue
  serial=path.stem.rsplit('-',1)[1]
  proof=root/f'DDTP-queue-owner-observed-{serial}-readback.json'
  for row in json.loads(path.read_text()):
   age=now-row.get('observed_at',0)
   retry=(row.get('status')=='read_error' or
          (row.get('status')=='capture_ready' and not proof.exists()))
   if 0<=age<(900 if retry else 86400):result.add(row['package'])
 return result

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--limit',type=int,default=5)
 args=ap.parse_args()
 if not 1<=args.limit<=10:ap.error('limit must be 1..10')
 with (ROOT/'.ddtp-existing-queue-producer.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  audits=sorted(p for p in ROOT.glob('DDTP-existing-owner-audit-*.json')
                if re.fullmatch(r'DDTP-existing-owner-audit-[0-9]{3,}\.json',p.name))
  # Recheck after a day when a previously observed revision may have changed.
  recent=recent_packages(audits,ROOT,time.time())
  serial=max([int(p.name.split('-')[4].split('.')[0]) for p in ROOT.glob('DDTP-existing-owner-audit-*.json*') if re.fullmatch(r'DDTP-existing-owner-audit-[0-9]{3,}\.json(?:\.incomplete-[0-9]+)?',p.name)]+[604])+1
  current=package_index(); indexed,_=current_submitted_index(ROOT); blocked=blocked_revisions()
  ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(
         (ROOT/'.ddtp-current-popcon.tsv').open(),delimiter='\t')}
  flagged={r['package'] for line in (ROOT/'DDTP-package-needs-check.jsonl').open()
           if (r:=json.loads(line)).get('stage')=='submit_existing'}
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session unavailable')
  queue={q['package'] for q in client.get_package_statuses()['pending_review']}
  names=sorted((flagged & queue)-recent,key=lambda n:ranks.get(n,999999))[:args.limit]
  audit=[]; rows=[]; proof={}
  for n in names:
   time.sleep(5)
   observation=None
   try:
    p=client.get_review_page(n)
    row=dict(package=n,popcon_rank=ranks.get(n),owner=p['owner'],
       original_short=p['short_orig'],original_long=p['long_orig'],
       candidate_short=p['short_trans'],candidate_long=p['long_trans'],
       source_sha256=sha(p['short_orig'],p['long_orig']))
    row['candidate_sha256']=candidate_sha(row)
    row['observed_at']=time.time()
    observation=dict(row,status='observed')
    audit.append(observation)
    if not eligible(row,indexed,blocked,current):continue
    desc,md5=matching_signed_description(n,row['original_short'],row['original_long'],
                                         next(iter(current[n])))
    observation['status']='capture_ready'
    row.update(description_id=desc,description_md5=next(iter(current[n])),
               advisory_only=True,language_checked=False,second_pass_checked=False,
               live_source_checked=True,review_stage='existing_owner_observed')
    rows.append(row)
    proof[n]=dict(owner='yeager',description_id=desc,public_description_md5=md5,source_sha256=row['source_sha256'],
                  candidate_sha256=row['candidate_sha256'],observed_at=time.time())
   except Exception as exc:
    if observation is None:
     audit.append(dict(package=n,status='read_error',error=str(exc)[:160],observed_at=time.time()))
    else:
     observation.update(status='read_error',error=str(exc)[:160])
  apath=ROOT/f'DDTP-existing-owner-audit-{serial:03}.json'
  write_new(apath,audit)
  if not rows: print('No eligible live revisions',flush=True);return
  batch=ROOT/f'DDTP-queue-owner-observed-{serial:03}.json'
  write_new(batch,rows)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True)
  h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
  write_new(batch.with_name(batch.stem+'-readback.json'),
            dict(read_only=True,batch_sha256=h(batch),audit_sha256=h(apath),packages=proof))
  print('Captured',len(rows),'read-only owner revisions',flush=True)

if __name__=='__main__':main()
