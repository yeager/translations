#!/usr/bin/env python3
"""Read-only public reconciliation for exact independently compared local drafts."""
import hashlib,importlib,json,sqlite3,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_offline_live_lookup import package_page_ids
observer=importlib.import_module('ddtp_observe_advisory_next_016')
ROOT=Path(__file__).resolve().parent
def main():
 db=sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro',uri=True)
 out=ROOT/'DDTP-nonqt-public-observations-298-299.jsonl'
 with out.open('x') as f:
  for batch in (298,299):
   review=json.loads((ROOT/f'DDTP-nonqt-independent-review-{batch}.json').read_text())
   for v in review['rows']:
    if v['finding']!='semantically_equivalent':continue
    row=db.execute('SELECT item,status,rank FROM jobs WHERE package=? AND source=? AND candidate=?',(v['package'],v['source_sha256'],v['candidate_sha256'])).fetchone()
    if not row:continue
    raw,status,rank=row; it=json.loads(raw)
    if status not in ('assistant_compared','local_compared'):continue
    if sha(it['original_short'],it['original_long'])!=v['source_sha256'] or sha(it['candidate_short'],it['candidate_long'])!=v['candidate_sha256']:continue
    rec=dict(package=v['package'],batch=batch,popcon_rank=rank,source_sha256=v['source_sha256'],candidate_sha256=v['candidate_sha256'],description_md5=it['description_md5'],expected_english=[it['original_short'],it['original_long']],proposed_swedish=[it['candidate_short'],it['candidate_long']],observed_at=time.time(),owner_observed=None,approval_observed=None)
    try:
     listing=observer.read('https://ddtp.debian.org/ddt.cgi?package='+v['package'])
     rec['listing_sha256']=hashlib.sha256(listing).hexdigest()
     ids=package_page_ids(listing.decode('utf-8','replace'))
     rec['result']='no_exact_public_source'
     for i in ids[:3]:
      url=f'https://ddtp.debian.org/ddt.cgi?desc_id={i}&language=sv'
      raw=observer.read(url); title,en,sv=observer.parse(raw)
      rec.setdefault('attempts',[]).append(dict(url=url,description_id=int(i),html_sha256=hashlib.sha256(raw).hexdigest(),title=title,english=en,swedish=sv,observed_at=time.time()))
      if not en or tuple(map(canon,en))!=tuple(map(canon,rec['expected_english'])):continue
      rec['matched_description_id']=int(i)
      rec['result']='source_exact_no_public_swedish' if not sv else ('source_and_candidate_exact' if tuple(map(canon,sv))==tuple(map(canon,rec['proposed_swedish'])) else 'source_exact_swedish_differs')
      break
    except Exception as exc:rec['result']='read_error';rec['error']=str(exc)[:250]
    f.write(json.dumps(rec,ensure_ascii=False)+'\n');f.flush()
    print(v['package'],rec['result'],flush=True)
 db.close()
if __name__=='__main__':main()
