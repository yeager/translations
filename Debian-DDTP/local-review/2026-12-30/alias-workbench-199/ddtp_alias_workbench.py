#!/usr/bin/env python3
"""Find live package aliases for exact signed descriptions and prepare review work."""
import argparse,fcntl,hashlib,json,re,time
from collections import defaultdict
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_batch_paths import archive_batches
from ddtp_queue_correct_worker import dc,sha
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description,DescriptionUnavailable
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
CHECKS=ROOT/'DDTP-alias-source-checks.jsonl'

def recent_unavailable(now):
 result=set()
 if CHECKS.exists():
  for line in CHECKS.read_text().splitlines():
   try:r=json.loads(line)
   except ValueError:continue
   if r.get('status')=='unavailable' and 0<=now-r.get('timestamp',0)<86400:
    result.add((r['description_md5'],r['package']))
 return result

def record_check(md5,name,status):
 with CHECKS.open('a') as f:
  f.write(json.dumps(dict(description_md5=md5,package=name,status=status,timestamp=time.time()))+'\n')

def alias_order(item):
 name=item[0]
 # Prefer ordinary binary packages over cross-toolchain and debug packages.
 return (bool(re.search(r'-(?:dbg|dbgsym)$|-(?:aarch64|alpha|arc|arm|hppa|i686|mips|powerpc|riscv|s390|sh4|sparc|x86-64)[a-z0-9-]*-linux-',name)),len(name),name)

def matching_draft(row,short,long):
 return (row.get('original_short')==short
    and tuple(' '.join(p.split()) for p in row.get('original_paragraphs',[]))==canon(long)
    and isinstance(row.get('candidate_short'),str) and bool(row['candidate_short'].strip())
    and isinstance(row.get('candidate_paragraphs'),list)
    and len(row['candidate_paragraphs'])==len(canon(long))
    and all(isinstance(p,str) and p.strip() for p in row['candidate_paragraphs']))

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--output',type=Path,required=True)
 ap.add_argument('--limit',type=int,default=12)
 ap.add_argument('--attempts',type=int,default=24)
 a=ap.parse_args()
 if not 1<=a.limit<=50 or not 1<=a.attempts<=100:ap.error('Invalid limits')
 if not a.output.name.startswith('DDTP-review-workbench-alias-') or a.output.exists():
  ap.error('Use a new alias workbench output path')
 with (ROOT/'.ddtp-alias-workbench.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  verify_indexes()
  sv={m for m,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
  by=defaultdict(list)
  for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
   for m,n,lines in descriptions(path):
    if not lines or not lines[0].startswith('Description-en: '):continue
    short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==m:
     by[m].append((n,short,long))
  covered=set(sv)
  for path in archive_batches(ROOT):
   covered.update(r.get('description_md5') for r in json.loads(path.read_text()))
  for path in ROOT.glob('DDTP-review-workbench-*.json'):
   try:
    data=json.loads(path.read_text())
    if isinstance(data,list):
     covered.update(r.get('description_md5') for r in data if r.get('live_source_checked'))
   except (ValueError,OSError):continue
  drafts=[]
  for path in ROOT.glob('DDTP-popcon-batch-*-utkast.json'):
   for row in json.loads(path.read_text()):
    m=row.get('description_md5')
    if m in covered or len(by.get(m,[]))<2:continue
    drafts.append(row)
  drafts.sort(key=lambda r:r.get('popcon_rank',2147483647))
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
  pending={r['package'] for r in client.get_package_statuses()['pending_review']}
  result=[];attempts=0;failures=0;seen=set()
  unavailable=recent_unavailable(time.time())
  for draft in drafts:
   m=draft['description_md5'];primary=draft['package']
   if m in seen:continue
   seen.add(m)
   if any(n in pending for n,_,_ in by[m]):continue
   per_source=0
   for name,short,long in sorted(by[m],key=alias_order):
    if name==primary or not matching_draft(draft,short,long):continue
    if (m,name) in unavailable:continue
    if requires_scope_review(short,long) or RISK.search(short+' '+long):continue
    if attempts>=a.attempts or len(result)>=a.limit or per_source>=2:break
    attempts+=1;per_source+=1
    try:
     desc,published=verify_description(dict(package=name,original_short=short,
       original_long=long),delay=10,with_publication=True)
    except (RuntimeError,OSError) as exc:
     print(name,'source unavailable',flush=True)
     if not isinstance(exc,OSError):
      record_check(m,name,'unavailable')
      unavailable.add((m,name))
     failures=failures+1 if isinstance(exc,OSError) else 0
     if failures>=3:raise RuntimeError('Repeated network failures') from exc
     continue
    failures=0
    record_check(m,name,'verified')
    if published:break
    row=dict(package=name,primary_package=primary,description_md5=m,description_id=desc,
      popcon_rank=draft['popcon_rank'],original_short=short,original_long=long,
      source_sha256=sha(short,long),status='language_review',live_source_checked=True,
      local_short=draft['candidate_short'],local_paragraphs=draft['candidate_paragraphs'],
      source_shared_with=primary,language_checked=False,second_pass_checked=False)
    result.append(row)
    write_json(a.output,result)
    print(name,'source verified',desc,flush=True)
    break
   if attempts>=a.attempts or len(result)>=a.limit:break
  if not a.output.exists():write_json(a.output,[])
  print('Verified aliases',len(result),'attempts',attempts,flush=True)
if __name__=='__main__':main()
