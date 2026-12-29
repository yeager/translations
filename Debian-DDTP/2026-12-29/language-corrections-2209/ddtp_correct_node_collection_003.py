#!/usr/bin/env python3
"""Resolve a false model objection to the literal source term for Node.js."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append,review_count
from ddtp_queue_review_corrected import canon,queue_item
from ddtp_send_parallel import validate,verify_description
from ddtp_surface_language import issues
from ddtp_workbench_semantic_stage import source_held

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-batch473-node-correction-003.json'
LOG=BATCH.with_suffix('.jsonl')
NAME='node-d3-collection'
def main():
 if LOG.exists():raise RuntimeError('Prior write requires reconciliation')
 row=next(r for r in json.loads((ROOT/'DDTP-batch473-fix-correction-001.json').read_text())
          if r['package']==NAME)
 # The source calls Node.js an engine. The first candidate preserves that
 # wording and also preserves event-based, server-side and JavaScript.
 assert row['original_long'].rstrip().endswith('Node.js is an event-based server-side JavaScript engine.')
 assert 'Node.js är en händelsebaserad JavaScript-motor på serversidan.' in row['candidate_long']
 if source_held(row) or issues(row):raise ValueError('Source or language hold')
 validate(row)
 if BATCH.exists():
  if json.loads(BATCH.read_text())!=[row]:raise ValueError('Batch changed')
 else:BATCH.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
 report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
 if not report.exists():
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
 qa=json.loads(report.read_text())
 if (qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest()
     or not qa['rows'][0]['all_five_reports_current'] or qa['lint_errors']
     or qa['rows'][0]['candidate_sha256']!=candidate_sha(row)):
  raise ValueError('QA changed')
 note=dict(package=NAME,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
  method='assistant_source_comparison',assessment='The English calls Node.js a server-side JavaScript engine. The Swedish preserves engine as motor, event-based as händelsebaserad and server-side as på serversidan. The model objections concerned the runtime/engine distinction; the source itself says engine.',
  model_disagreement='Recorded in batch 001 and 002 semantic reports.',timestamp=time.time())
 (ROOT/'DDTP-batch473-node-correction-003-assessment.json').write_text(json.dumps(note,ensure_ascii=False,indent=2)+'\n')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 q=queue_item(c,NAME);p=c.get_review_page(NAME)
 if (not q or p['owner']!='yeager' or canon(p['short_orig'])!=canon(row['original_short'])
     or canon(p['long_orig'])!=canon(row['original_long'])
     or sha(p['short_trans'],p['long_trans'])!=row['translation_sha256']):
  raise ValueError('Live revision changed')
 count=review_count(q.get('note'))
 desc=verify_description(row,delay=15);time.sleep(15)
 base=dict(package=NAME,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
           description_id=desc,account='yeager')
 append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
 try:
  result=correct_one(c,'yeager',row,owner_edit=True,expected_owner='yeager',expected_review_count=count)
  append(LOG,dict(base,**result,timestamp=time.time()))
  print(NAME,result['status'],flush=True)
 except Exception as exc:
  append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
  raise
if __name__=='__main__':main()
