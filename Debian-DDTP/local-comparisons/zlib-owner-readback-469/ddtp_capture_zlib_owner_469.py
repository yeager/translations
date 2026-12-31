#!/usr/bin/env python3
"""Bind a historical zlib save receipt to a fresh read-only owner check."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_alla_granskningar import lint_report_current
import hashlib
ROOT=Path(__file__).resolve().parent
def main():
 batch=ROOT/'DDTP-zlib-existing-pending-029.json'
 row=json.loads(batch.read_text())[0]
 qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert qa['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 check=qa['rows'][0]
 assert check['all_five_reports_current'] and not check['lint_errors']
 assert check['source_sha256']==sha(row['original_short'],row['original_long'])
 assert check['candidate_sha256']==candidate_sha(row)
 receipts=[json.loads(l) for l in (ROOT/'DDTP-zlib-force-submission.jsonl').read_text().splitlines()]
 receipt=next(r for r in reversed(receipts) if r.get('status')=='saved_verified'
    and r.get('account')=='yeager' and r.get('package')==row['package']
    and r.get('source_sha256')==row['source_sha256'] and r.get('candidate_sha256')==candidate_sha(row))
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/axel'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('axel'):raise RuntimeError('Session unavailable')
 page=client.get_review_page(row['package'])
 if (page['owner']!='yeager' or any(canon(page[a])!=canon(row[b]) for a,b in
   [('short_orig','original_short'),('long_orig','original_long'),
    ('short_trans','candidate_short'),('long_trans','candidate_long')])):
  raise ValueError('Live revision differs')
 proof=dict(package=row['package'],source_sha256=row['source_sha256'],
  candidate_sha256=candidate_sha(row),owner=page['owner'],description_id=receipt['description_id'],
  observed_at=time.time(),method='authenticated_exact_source_and_target_readback',
  batch_sha256=qa['batch_sha256'],save_receipt_timestamp=receipt['timestamp'])
 path=ROOT/'DDTP-zlib-owner-readback-469.json'
 with path.open('x') as f:json.dump(proof,f,indent=2);f.write('\n')
 print('Exact owner readback saved',flush=True)
if __name__=='__main__':main()
