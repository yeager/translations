#!/usr/bin/env python3
"""Read-only paced public DDTP reconciliation of the next ranked source-matched jobs."""
import hashlib,html,json,re,sqlite3,time,urllib.request
from pathlib import Path
from ddtp_queue_review_corrected import canon
from ddtp_offline_live_lookup import package_page_ids
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'DDTP-advisory-next-public-observations-016.jsonl'
def digest(raw):return hashlib.sha256(raw).hexdigest()
last=0
def read(url):
 global last
 time.sleep(max(0,12-(time.monotonic()-last)))
 try:
  with urllib.request.urlopen(url,timeout=30) as r:return r.read()
 finally:last=time.monotonic()
def parse(raw):
 body=raw.decode('utf-8','replace')
 title=re.search(r'<title>(.*?)</title>',body,re.I|re.S)
 blocks=[html.unescape(re.sub(r'<[^>]+>','',b)) for b in re.findall(r'<pre\b[^>]*>(.*?)</pre>',body,re.I|re.S)]
 def field(name):
  pat=rf'^{re.escape(name)}: ([^\n]*)\n(.*?)(?=^[A-Za-z][A-Za-z0-9-]*: |\Z)'
  m=next((m for b in blocks if (m:=re.search(pat,b,re.M|re.S))),None)
  return (m[1],m[2]) if m else None
 return html.unescape(title[1]) if title else '',field('Description'),field('Description-sv')
def main():
 db=sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro',uri=True)
 from ddtp_current_description_index import package_index
 from ddtp_queue_correct_worker import sha
 current=package_index()
 seen={r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-200-202-public-observations.jsonl').read_text().splitlines())}
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-001.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-002.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-003.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-004.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-005.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-006.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-007.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-008.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-009.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-010.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-011.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-012.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-013.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-014.jsonl').read_text().splitlines()))
 seen.update(r['package'] for r in map(json.loads,(ROOT/'DDTP-advisory-next-public-observations-015.jsonl').read_text().splitlines()))
 jobs=[];names=set()
 for n,source,candidate,rank,raw,status,evidence in db.execute(
     "SELECT package,source,candidate,rank,item,status,evidence FROM jobs WHERE status IN ('manual_required','needs_check') ORDER BY rank,package"):
  if n in seen or n in names:continue
  item=json.loads(raw);ev=json.loads(evidence or '{}')
  if not (ev.get('existing_translation_check') or {}).get('description_id'):continue
  if item.get('description_md5') not in current.get(n,set()):continue
  if sha(item['original_short'],item['original_long'])!=source or sha(item['candidate_short'],item['candidate_long'])!=candidate:continue
  jobs.append((rank,'next-016',n,(source,candidate,raw,status,evidence)));names.add(n)
  if len(jobs)==15:break
 db.close()
 with OUT.open('x') as out:
  for rank,batch,n,(source,candidate,raw,status,evidence) in sorted(jobs):
   item=json.loads(raw);ev=json.loads(evidence or '{}')
   desc=(ev.get('existing_translation_check') or {}).get('description_id') or item.get('description_id')
   record=dict(package=n,batch=batch,popcon_rank=rank,source_sha256=source,candidate_sha256=candidate,
     local_status=status,description_md5=item.get('description_md5'),description_id=desc,
     expected_english=[item['original_short'],item['original_long']],
     proposed_swedish=[item['candidate_short'],item['candidate_long']],
     observed_at=time.time(),owner_observed=None,approval_observed=None)
   try:
    if not desc:
     listing=read('https://ddtp.debian.org/ddt.cgi?package='+n)
     record['listing_sha256']=digest(listing)
     ids=package_page_ids(listing.decode('utf-8','replace'))
    else:ids=[str(desc)]
    if not ids:record['result']='no_public_description_id'
    for i in ids[:3]:
     url=f'https://ddtp.debian.org/ddt.cgi?desc_id={i}&language=sv'
     raw=read(url);title,en,sv=parse(raw)
     attempt=dict(url=url,description_id=int(i),html_sha256=digest(raw),title=title,
        english=en,swedish=sv,observed_at=time.time())
     record.setdefault('attempts',[]).append(attempt)
     if not en or tuple(map(canon,en))!=tuple(map(canon,record['expected_english'])):continue
     record['matched_description_id']=int(i)
     if not sv:record['result']='source_exact_no_public_swedish'
     else:
      record['result']=('source_and_candidate_exact' if tuple(map(canon,sv))==
       tuple(map(canon,record['proposed_swedish'])) else 'source_exact_swedish_differs')
     break
    if 'result' not in record:record['result']='source_not_matched'
   except Exception as exc:record['result']='read_error';record['error']=str(exc)[:250]
   out.write(json.dumps(record,ensure_ascii=False)+'\n');out.flush()
   print(n,record['result'],flush=True)
if __name__=='__main__':main()
