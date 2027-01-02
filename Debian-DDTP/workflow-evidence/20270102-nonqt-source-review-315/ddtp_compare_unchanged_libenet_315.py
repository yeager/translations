#!/usr/bin/env python3
"""Compare the exact unchanged ENet translation against signed English and QA."""
import hashlib,json,subprocess,sys,time
from ddtp_offline_review import ROOT,SPOOL,connect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_public_correction_source import verify_current_signed_source
from ddtp_signed_published_sources import signed_pairs
from ddtp_current_description_index import package_index
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
from ddtp_semantic_hold import semantic_hold
from ddtp_comparison_locks import comparison_group_lock
NAME='libenet7'
SOURCE='df0e7cde67727fa7a715dd72c91429781680dbe2ed8df85ef2cc46825dff3024'
CANDIDATE='137606cb136825947321e034b55c36e6b847932ef39f53c2b008cdaa9ef98621'
def main():
 db=connect()
 try:
  row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='local_compared'",(NAME,SOURCE,CANDIDATE)).fetchone()
  assert row,'Revision changed'
  item=json.loads(row[0]);assert sha(item['original_short'],item['original_long'])==SOURCE and candidate_sha(item)==CANDIDATE
  assert item['description_md5'] in package_index().get(NAME,set())
  assert item['description_md5'] not in signed_pairs()
  verify_current_signed_source(item)
  assert not semantic_hold(item) and not issues(item) and not triage(item)['issues']
  assert not structure_issues(item['original_long'],item['candidate_long'])
  item=dict(item,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(item)
  raw=(json.dumps([item],ensure_ascii=False,indent=2)+'\n').encode()
  batch=SPOOL/('batch-'+hashlib.sha256(raw).hexdigest()[:20]+'.json')
  if not batch.exists():batch.write_bytes(raw)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],cwd=ROOT,check=True)
  report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert report['batch_sha256']==hashlib.sha256(raw).hexdigest()
  q,=report['rows']
  assert q['source_sha256']==SOURCE and q['candidate_sha256']==CANDIDATE and q['all_five_reports_current'] and not q['lint_errors']
  with comparison_group_lock([(0,('yeager',NAME,SOURCE,CANDIDATE),item)],'yeager') as locked:
   assert len(locked)==1
   with db:
    assert not db.execute("select 1 from jobs where package=? and source=? and status in ('assistant_compared','staging','staged','existing_stage')",(NAME,SOURCE)).fetchone()
    ev=dict(package=NAME,source_sha256=SOURCE,candidate_sha256=CANDIDATE,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Compared ENet purpose, optional ordered reliable delivery and the explicit exclusion of higher-level services. Swedish INTE retains the negation.',item=item,qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')))
    assert db.execute("update jobs set status='assistant_compared',item=?,evidence=?,retry=0 where package=? and source=? and candidate=? and status='local_compared'",(json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False),NAME,SOURCE,CANDIDATE)).rowcount==1
  out=dict(batch=batch.name,batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[dict(package=NAME,source_sha256=SOURCE,previous_candidate_sha256=CANDIDATE,candidate_sha256=CANDIDATE,manual_note=ev['manual_note'],independent_account_review=False,live_submission=False)])
  (ROOT/'DDTP-nonqt-review-315.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
  print('Unchanged exact revision queued for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
