#!/usr/bin/env python3
"""Run the standard separate local comparison for three exact corrected drafts."""
import json,time
from ddtp_offline_review import ROOT,SPOOL,connect,record_separate_comparison
from ddtp_model_account_review import compare_group_resilient,segments,unsupported_script
from ddtp_comparison_locks import comparison_group_lock
from ddtp_queue_correct_worker import sha,candidate_sha

NAMES={'libgeos-dev','calc-common','libgtkd-3-0'}
def main():
 ev=json.loads((ROOT/'DDTP-manual-hold-review-172-evidence.json').read_text())
 batch=SPOOL/ev['batch'];rows=json.loads(batch.read_text())
 jobs=[(0,('malin',r['package'],r['source_sha256'],candidate_sha(r)),r) for r in rows]
 assert {key[1] for _,key,_ in jobs}==NAMES
 db=connect();output=[]
 try:
  with comparison_group_lock(jobs,'malin') as locked:
   if len(locked)!=len(jobs):
    print('Some revisions locked; comparison deferred',flush=True);return
   for _,key,item in locked:
    state=db.execute('SELECT status FROM jobs WHERE package=? AND source=? AND candidate=?',key[1:]).fetchone()
    assert state and state[0]=='assistant_compared'
    assert sha(item['original_short'],item['original_long'])==key[2]
   results,errors=compare_group_resilient(locked)
   with db:
    for _,key,item in locked:
     if key not in results:
      output.append(dict(package=key[1],source_sha256=key[2],candidate_sha256=key[3],error=errors.get(key,'missing result')))
      continue
     result=results[key];pairs=segments(item)
     passed=(bool(pairs) and len(result)==len(pairs) and all(
       r.get('index')==i and r.get('verdict')=='equivalent'
       and isinstance(r.get('reason'),str) and r['reason'].strip()
       and not unsupported_script(r['reason'],*pairs[i]) for i,r in enumerate(result)))
     updated=record_separate_comparison(db,key[1:],result,passed)
     output.append(dict(package=key[1],source_sha256=key[2],candidate_sha256=key[3],
       passed=passed,recorded=updated,segments=result,independent_account_review=False))
  (ROOT/'DDTP-three-separate-comparison-172.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
  print([(r['package'],r.get('passed'),r.get('recorded')) for r in output],flush=True)
 finally:db.close()
if __name__=='__main__':main()
