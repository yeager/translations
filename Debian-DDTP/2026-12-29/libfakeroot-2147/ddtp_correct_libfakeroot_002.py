#!/usr/bin/env python3
"""Correct the Swedish description of libfakeroot after exact live checks."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append,review_count
from ddtp_queue_review_corrected import canon,queue_item
from ddtp_send_parallel import validate,verify_description
from ddtp_model_account_review import compare

ROOT=Path(__file__).resolve().parent
NAME='libfakeroot'
BATCH=ROOT/'DDTP-libfakeroot-correction-002.json'
LOG=ROOT/'DDTP-libfakeroot-correction-002.jsonl'
SEM=ROOT/'DDTP-libfakeroot-correction-002-semantic.json'

def main():
 if LOG.exists():raise RuntimeError('Prior attempt requires reconciliation')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 q=queue_item(c,NAME);p=c.get_review_page(NAME)
 old='Det lägger omslag runt getuid(), chown(), stat() och\n andra funktioner för filhantering, så att vanliga användare exempelvis kan'
 new='Det använder omslagsfunktioner för getuid(), chown(),\n stat() och andra funktioner för filhantering, så att vanliga användare\n exempelvis kan'
 if (not q or p['owner']!='yeager' or review_count(q.get('note'))!=0
     or p['short_orig']!='tool for simulating superuser privileges - shared libraries'
     or p['long_trans'].count(old)!=1
     or 'It puts wrappers around getuid(), chown(),' not in p['long_orig']):
  raise ValueError('Live source or owner revision changed')
 r=dict(package=NAME,original_short=p['short_orig'],original_long=p['long_orig'],
   source_sha256=sha(p['short_orig'],p['long_orig']),
   translation_sha256=sha(p['short_trans'],p['long_trans']),
   candidate_short=p['short_trans'],candidate_long=p['long_trans'].replace(old,new).replace(
     'Det här paketet innehåller biblioteken för LD_PRELOAD.',
     'Det här paketet innehåller LD_PRELOAD-biblioteken.'),
   language_checked=True,advisory_only=True)
 from ddtp_workbench_semantic_stage import source_held
 if source_held(r):raise ValueError("Source held")
 validate(r)
 if BATCH.exists():
  if json.loads(BATCH.read_text())!=[r]:raise ValueError('Existing batch differs')
 else:BATCH.write_text(json.dumps([r],ensure_ascii=False,indent=2)+'\n')
 report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
 if not report.exists():
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
 qa=json.loads(report.read_text())
 if (qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest()
     or not qa['rows'][0]['all_five_reports_current'] or qa['lint_errors']
     or qa['rows'][0]['candidate_sha256']!=candidate_sha(r)):
  raise ValueError('QA differs')
 first=compare(r,'yeager');second=compare(r,'malin')
 SEM.write_text(json.dumps(dict(batch_sha256=qa['batch_sha256'],source_sha256=r['source_sha256'],
    candidate_sha256=candidate_sha(r),first=first,second=second,
    method='two local source comparison prompts',model='qwen3-local',checked_at=time.time()),
    ensure_ascii=False,indent=2)+'\n')
 if not all(x['verdict']=='equivalent' for x in first+second):
  print('Semantic comparison needs review; no write',flush=True);return
 desc=verify_description(r,delay=15);time.sleep(15)
 base=dict(package=NAME,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
           description_id=desc,account='yeager')
 append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
 try:
  result=correct_one(c,'yeager',r,owner_edit=True,initial_only=True,
                     expected_owner='yeager',expected_review_count=0)
  append(LOG,dict(base,**result,timestamp=time.time()))
  print(NAME,result['status'],flush=True)
 except Exception as exc:
  append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
  raise
if __name__=='__main__':main()
