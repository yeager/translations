#!/usr/bin/env python3
"""Compare three highest-ranked eligible local revisions under shared locks."""
import hashlib,json,sqlite3,subprocess,sys
from ddtp_offline_review import ROOT,SPOOL,connect,record_separate_comparison
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_workbench_semantic_stage import source_held
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
from ddtp_model_account_review import compare_group_resilient,segments,unsupported_script
from ddtp_comparison_locks import comparison_group_lock

NAMES=('libhandy-1-0','libraw1394-11','dconf-cli')
def main():
 idx=package_index();sv=signed_pairs();db=connect()
 try:
  jobs=[]
  for name in NAMES:
   matches=db.execute("select source,candidate,item,evidence from jobs where package=? and status='assistant_compared'",(name,)).fetchall()
   assert len(matches)==1
   src,cand,raw,ev=matches[0];item=json.loads(raw);e=json.loads(ev)
   assert e.get('manual_note') and not e.get('separate_local_comparison')
   assert sha(item['original_short'],item['original_long'])==src and candidate_sha(item)==cand
   assert item['description_md5'] in idx.get(name,set()) and item['description_md5'] not in sv
   assert not source_held(item) and not requires_scope_review(item['original_short'],item['original_long'])
   assert not RISK.search(item['original_short']+' '+item['original_long'])
   assert not structure_issues(item['original_long'],item['candidate_long'])
   assert not issues(item) and not triage(item)['issues']
   validate(dict(item,language_checked=True))
   jobs.append((0,('malin',name,src,cand),item))
  raw=(json.dumps([r for _,_,r in jobs],ensure_ascii=False,indent=2)+'\n').encode()
  batch=SPOOL/('batch-'+hashlib.sha256(raw).hexdigest()[:20]+'.json')
  if not batch.exists():batch.write_bytes(raw)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT)
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
  checks={r['package']:r for r in qa['rows']}
  for _,key,_ in jobs:
   q=checks[key[1]]
   assert q['source_sha256']==key[2] and q['candidate_sha256']==key[3] and q['all_five_reports_current'] and not q['lint_errors']
  output=[]
  with comparison_group_lock(jobs,'malin') as locked:
   if len(locked)!=len(jobs):
    print('Comparison deferred: revision locked',flush=True);return
   for _,key,item in locked:
    state=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',key[1:]).fetchone()
    if not state or state[0]!='assistant_compared' or json.loads(state[1] or '{}').get('separate_local_comparison'):
     print('Comparison deferred: revision advanced',flush=True);return
   results,errors=compare_group_resilient(locked)
   with db:
    for _,key,item in locked:
     if key not in results:
      output.append(dict(package=key[1],source_sha256=key[2],candidate_sha256=key[3],error=errors.get(key,'missing result')));continue
     result=results[key];pairs=segments(item)
     passed=bool(pairs) and len(result)==len(pairs) and all(
      r.get('index')==i and r.get('verdict')=='equivalent'
      and isinstance(r.get('reason'),str) and r['reason'].strip()
      and not unsupported_script(r['reason'],*pairs[i]) for i,r in enumerate(result))
     updated=record_separate_comparison(db,key[1:],result,passed)
     output.append(dict(package=key[1],source_sha256=key[2],candidate_sha256=key[3],
      passed=passed,recorded=updated,segments=result,independent_account_review=False))
  (ROOT/'DDTP-top-pending-separate-176.json').write_text(json.dumps(dict(batch=batch.name,rows=output),ensure_ascii=False,indent=2)+'\n')
  print([(r['package'],r.get('passed'),r.get('recorded')) for r in output],flush=True)
 finally:db.close()
if __name__=='__main__':main()
