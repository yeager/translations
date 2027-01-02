#!/usr/bin/env python3
"""Read-only comparison of local priority drafts with existing revision evidence."""
import hashlib,json
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import normalized

def main():
 evidence={r['package']:r for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
 ids={r['package']:r for r in json.loads((ROOT/'DDTP-priority-public-ids-165-166.json').read_text())}
 receipts={}
 for line in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines():
  r=json.loads(line);receipts[r.get('package')]=r
 results=[]
 for n in (165,166):
  ev=json.loads((ROOT/f'DDTP-manual-hold-review-{n}-evidence.json').read_text())
  batch=SPOOL/ev['batch'];qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert hashlib.sha256(batch.read_bytes()).hexdigest()==ev['batch_sha256']==qa['batch_sha256']
  for row in json.loads(batch.read_text()):
   name=row['package'];src=sha(row['original_short'],row['original_long']);cand=candidate_sha(row)
   prior=evidence.get(name);lookup=ids.get(name,{})
   result=dict(package=name,source_sha256=src,candidate_sha256=cand,
               description_md5=row['description_md5'],public_lookup=lookup.get('outcome','not_checked'),
               public_description_id=lookup.get('description_id'),decision='hold_no_verified_public_id')
   if prior:
    old=next(r for r in json.loads((ROOT/prior['batch']).read_text()) if r['package']==name)
    same=(old.get('description_md5')==row['description_md5'] and
          normalized(old['original_short'])==normalized(row['original_short']) and
          normalized(old['original_long'])==normalized(row['original_long']))
    receipt=receipts.get(name,{})
    result.update(existing_batch=prior['batch'],existing_source_sha256=prior['source_sha256'],
       existing_candidate_sha256=prior['candidate_sha256'],existing_description_id=old.get('description_id'),
       normalized_source_matches=same,existing_receipt_status=receipt.get('status'),
       existing_receipt_reason=receipt.get('reason'),existing_receipt_description_id=receipt.get('description_id'),
       public_id_matches_existing=bool(lookup.get('description_id') and lookup.get('description_id')==old.get('description_id')),
       receipt_matches_existing=(receipt.get('source_sha256')==prior['source_sha256']
          and receipt.get('candidate_sha256')==prior['candidate_sha256']),
       decision='retain_existing_no_duplicate' if same else 'hold_source_reconciliation')
   results.append(result)
 out=ROOT/'DDTP-priority-reconciliation-165-166.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print([(r['package'],r['decision'],r.get('existing_receipt_status')) for r in results])
if __name__=='__main__':main()
