#!/usr/bin/env python3
"""Stage one exact locally compared revision after fresh public source verification."""
import fcntl,hashlib,json,sqlite3
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL
from ddtp_offline_live_lookup import lookup
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_source_identity import source_identity
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_workbench_semantic_stage import stage,source_held,comparison_metadata,EVIDENCE
from ddtp_send_parallel import validate

def main():
 db=sqlite3.connect('file:'+str(SPOOL/'queue.sqlite3')+'?mode=ro',uri=True)
 matches=db.execute("select source,candidate,item,evidence from jobs where package='evolution' and status='local_compared'").fetchall()
 assert len(matches)==1
 src,cand,raw,ev=matches[0];item=json.loads(raw);entry=json.loads(ev)
 assert sha(item['original_short'],item['original_long'])==src and candidate_sha(item)==cand
 assert comparison_metadata(entry)['second_pass_checked']
 assert item['description_md5'] in package_index().get('evolution',set())
 assert item['description_md5'] not in signed_pairs()
 assert not source_held(item)
 item=dict(item,description_id=290686,live_source_checked=True,language_checked=True)
 validate(item)
 desc,published=lookup(item,delay=8,max_ids=3)
 if published:raise ValueError('Live source already translated')
 assert desc==290686
 entry=dict(entry,item=item)
 raw=(json.dumps([item],ensure_ascii=False,indent=2)+'\n').encode()
 batch=SPOOL/('batch-'+hashlib.sha256(raw).hexdigest()[:20]+'.json')
 if not batch.exists():batch.write_bytes(raw)
 import subprocess,sys
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT)
 qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
 check=qa['rows'][0]
 assert check['source_sha256']==src and check['candidate_sha256']==cand and check['all_five_reports_current'] and not check['lint_errors']
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  identity=source_identity(item)
  assert identity is not None
  evidence=json.loads(EVIDENCE.read_text())
  for e in evidence:
   if e['package']!='evolution':continue
   path=ROOT/e['batch']
   if not path.exists():raise ValueError('Existing evidence batch missing')
   old=next((r for r in json.loads(path.read_text()) if r.get('package')=='evolution'),None)
   if not old or source_identity(old) is None or source_identity(old)==identity:
    print('Existing source evidence retained');return
  stage([(item,entry)])
 print('Staged exact evolution revision; no live submission performed')
if __name__=='__main__':main()
