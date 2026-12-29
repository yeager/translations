#!/usr/bin/env python3
"""Resolve three source/model disagreements with explicit source comparisons."""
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
from ddtp_promote_workbench import wrap

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-batch473-language-correction-002.json'
LOG=BATCH.with_suffix('.jsonl')
NOTES={
 'r-cran-prodlim': 'Product-limit estimation is represented by produktgränsskattning. Censored event history analysis and both named methods are retained.',
 'r-cran-rcmdcheck': 'The source calls R CMD check programmatically and captures individual check results. The revised wording explicitly collects those results.',
 'node-d3-color': 'The final paragraph retains event-based, server-side, JavaScript and engine. The model objection omitted the explicit på serversidan.'
}

def main():
 if LOG.exists():raise RuntimeError('Prior writes require reconciliation')
 source=json.loads((ROOT/'DDTP-batch473-language-correction-001.json').read_text())
 rows=[r for r in source if r['package'] in NOTES]
 if len(rows)!=len(NOTES):raise ValueError('Missing source')
 for r in rows:
  if r['package']=='r-cran-rcmdcheck':
   r['candidate_short']='Kör ”R CMD check” från R och samlar in resultaten'
   r['candidate_long']=wrap(' '.join(r['candidate_long'].replace(
       'hämtar resultaten','samlar in resultaten').split()))
  if source_held(r) or issues(r):raise ValueError('Source or language hold')
  validate(r)
 BATCH.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
 qa=json.loads(report.read_text())
 if qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest() or qa['lint_errors']:
  raise ValueError('QA changed')
 checks={r['package']:r for r in qa['rows']}
 notes=[]
 for r in rows:
  check=checks[r['package']]
  if not check['all_five_reports_current'] or check['candidate_sha256']!=candidate_sha(r):
   raise ValueError('Stale QA')
  notes.append(dict(package=r['package'],source_sha256=r['source_sha256'],
    candidate_sha256=candidate_sha(r),method='assistant_source_comparison',
    assessment=NOTES[r['package']],model_disagreement='Recorded in batch 001 semantic report.'))
 (ROOT/(BATCH.stem+'-assessment.json')).write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 for r in rows:
  name=r['package']
  q=queue_item(c,name)
  if not q:print(name,'not pending',flush=True);continue
  p=c.get_review_page(name)
  if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
      or canon(p['long_orig'])!=canon(r['original_long'])
      or sha(p['short_trans'],p['long_trans'])!=r['translation_sha256']):
   print(name,'revision changed; deferred',flush=True);continue
  count=review_count(q.get('note'))
  desc=verify_description(r,delay=15);time.sleep(15)
  base=dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
            description_id=desc,account='yeager')
  append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(c,'yeager',r,owner_edit=True,expected_owner='yeager',expected_review_count=count)
   append(LOG,dict(base,**result,timestamp=time.time()))
   print(name,result['status'],flush=True)
  except Exception as exc:
   append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
   print(name,'needs_check',type(exc).__name__,flush=True)
  time.sleep(15)
if __name__=='__main__':main()
