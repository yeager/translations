#!/usr/bin/env python3
"""Read back terminal or uncertain post-review revisions without writing to DDTSS."""
import argparse,fcntl,html,json,re,time,urllib.request
from datetime import datetime,timezone
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha,sha,append
from ddtp_queue_review_corrected import canon
from ddtp_content_scope import requires_scope_review
ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-terminal-public-readbacks.jsonl'
REVIEWS=ROOT/'DDTP-assistent-ordered-reviews-001.jsonl'

def parse_page(body,package,desc):
 title=re.search(r'<title>(.*?)</title>',body,re.I|re.S)
 if not title or not re.search(rf'package:\s*{re.escape(package)}\s*-\s*desc_id:\s*{int(desc)}\s*-\s*language:\s*sv',html.unescape(title[1]),re.I):
  raise ValueError('Public page identity mismatch')
 clean=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
 en=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
 sv=re.search(r'<pre>\s*Description-sv: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
 if not en:raise ValueError('English source not found')
 return (clean(en[1]),clean(en[2])), ((clean(sv[1]),clean(sv[2])) if sv else None)

def classify(source,swedish,row):
 if tuple(map(canon,source))!=tuple(map(canon,(row['original_short'],row['original_long']))):
  return 'source_differs'
 if not swedish or not swedish[0].strip() or 'not translated' in swedish[1] or '<trans>' in swedish[1]:
  return 'partial_or_missing'
 return ('verified' if tuple(map(canon,swedish))==
         tuple(map(canon,(row['candidate_short'],row['candidate_long']))) else 'different')

def read(path):
 return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--limit',type=int,default=3)
 ap.add_argument('--package')
 ap.add_argument('--recheck',action='store_true',help='Recheck one named package immediately')
 a=ap.parse_args()
 if not 1<=a.limit<=10:ap.error('limit must be 1..10')
 if a.recheck and not a.package:ap.error('--recheck requires --package')
 with (ROOT/'.ddtp-terminal-public-readback.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  records,rows=current_submitted_index(ROOT)
  reviews=read(REVIEWS)
  latest={}
  for r in reviews:
   key=(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
   latest.setdefault(key,[]).append(r)
  checks={}
  for r in read(LOG):
   checks[(r['package'],r['source_sha256'],r['candidate_sha256'],r['description_id'])]=r
  due=[]
  for key,events in latest.items():
   n,s,c=key
   if a.package and n!=a.package:continue
   last=events[-1];row=rows.get(n);record=records.get(n,{})
   desc=record.get('description_id')
   terminal=(last.get('status')=='published' or
      (last.get('status')=='needs_check' and 'absent from queue, public text not exact' in last.get('error','')))
   if (not terminal or not row or not desc or row['source_sha256']!=s or candidate_sha(row)!=c
       or sha(row['original_short'],row['original_long'])!=s
       or requires_scope_review(row['original_short'],row['original_long'])):continue
   old=checks.get((*key,desc),{})
   if not a.recheck and (old.get('status')=='verified' or time.time()-old.get('checked_at',0)<3600):continue
   due.append((old.get('checked_at',0),row.get('popcon_rank') or 999999,n,s,c,desc,row))
  for _,_,n,s,c,desc,row in sorted(due)[:a.limit]:
   result=dict(package=n,source_sha256=s,candidate_sha256=c,description_id=desc,checked_at=time.time())
   try:
    url=f'https://ddtp.debian.org/ddt.cgi?desc_id={int(desc)}&language=sv'
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ddtp-sv-verifier/1.0'}),timeout=30) as f:
     source,sv=parse_page(f.read().decode('utf-8','replace'),n,desc)
    result.update(status=classify(source,sv,row),url=url)
   except (OSError,ValueError) as exc:result.update(status='error',reason=str(exc)[:180])
   append(LOG,result)
   print(n,result['status'],flush=True)
   time.sleep(15)
if __name__=='__main__':main()
