#!/usr/bin/env python3
"""Apply independently checked pending revisions through the existing ordered worker."""
import json, time, subprocess, sys
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, append
from ddtp_account_language_pass import EVIDENCE, load_passes, account_pass
from ddtp_finish_reconciled_463 import receipt
from ddtp_ordered_model_worker import previous_review_times, read, LOG
from ddtp_record_pending_reconciliation_561_562 import verified, BATCH, digest

ROOT=Path(__file__).resolve().parent
PROOF=ROOT/'DDTP-alma-local-pending-comparison-561-562.json'

def main():
 proof=json.loads(PROOF.read_text())
 if proof['pending_sha256'] != digest(ROOT/'DDTP-pending-reconciliation-561-562.json') or proof['qa_input_sha256'] != digest(BATCH) or proof['qa_report_sha256'] != digest(ROOT/proof['qa_report_file']):
  raise ValueError('Changed proof inputs')
 rows=json.loads(BATCH.read_text())
 findings={r['package']:r for r in proof['rows']}
 for row in rows:
  n=row['package']; s=row['source_sha256']; c=candidate_sha(row); f=findings[n]
  if (f['source_sha256'],f['candidate_sha256'])!=(s,c) or f['verdict']!='equivalent' or not f['qa_tools_current'] or f['qa_lint_errors'] or any(x['verdict']!='equivalent' for x in f['segments']):
   raise ValueError('Invalid semantic evidence '+n)
  if receipt(n,s,c,'alma','published'):
   print(n,'already published',flush=True); continue
  if not all(receipt(n,s,c,a,'reviewed') for a in ('malin','axel')):
   print(n,'prior receipt missing',flush=True); continue
  times=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),'alma')
  prior=times.get((n,s,c))
  if not prior: raise ValueError('Ordered prior receipt missing '+n)
  decision=account_pass(load_passes(),'alma',row,c)
  if not decision or decision.get('compared_at',0)<prior:
   append(EVIDENCE,dict(account='alma',package=n,source_sha256=s,candidate_sha256=c,method='assistant_separate_source_comparison',compared_at=time.time(),note='; '.join(x['reason'] for x in f['segments']),proof_sha256=digest(PROOF)))
  subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_ordered_model_worker.py'),'--account','alma','--package',n,'--phase','apply','--limit','1'],check=True)
  print(n,'publication receipt',receipt(n,s,c,'alma','published'),flush=True)
  time.sleep(15)

if __name__=='__main__': main()
