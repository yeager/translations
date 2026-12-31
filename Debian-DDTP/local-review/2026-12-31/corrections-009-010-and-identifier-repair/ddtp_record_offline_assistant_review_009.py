#!/usr/bin/env python3
"""Record the actual local source comparisons for the six corrected drafts."""
import hashlib,json,time
from pathlib import Path
from ddtp_offline_review import connect,ROOT,sha,candidate_sha

def main():
 manifest=json.loads((ROOT/'DDTP-offline-priority-corrections-009.json').read_text())
 db=connect();count=0
 with db:
  for m in manifest:
   key=(m['package'],m['source_sha256'],m['candidate_sha256'])
   row=db.execute('SELECT item,status,evidence FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
   if not row or row[1]!='model_pending':continue
   item=json.loads(row[0]);qa_path=Path(json.loads(row[2])['qa_report'])
   qa=json.loads(qa_path.read_text())
   batch=qa_path.with_name(qa_path.name.replace('-alla-granskningar.json','.json'))
   q=next(r for r in qa['rows'] if r['package']==key[0])
   assert hashlib.sha256(batch.read_bytes()).hexdigest()==qa['batch_sha256']
   assert sha(item['original_short'],item['original_long'])==key[1] and candidate_sha(item)==key[2]
   assert q['source_sha256']==key[1] and q['candidate_sha256']==key[2]
   assert q['all_five_reports_current'] and not q['lint_errors'] and m['note']
   entry=dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
      manual_note=m['note'],compared_at=time.time(),item=item,
      status='local_assistant_compared',independent_account_review=False)
   db.execute("UPDATE jobs SET status='assistant_compared',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
              (json.dumps(entry,ensure_ascii=False),*key))
   count+=1
 print('Recorded local source comparisons',count)
if __name__=='__main__':main()
