#!/usr/bin/env python3
"""Audit exact targeted revisions with ordered account receipts and later public readback."""
import json, re, time
from datetime import datetime
from pathlib import Path
from ddtp_verified_completion import receipts, chain_for, identity
from ddtp_account_language_pass import load_passes, account_pass
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent

def lines(path):
 if not path.exists(): return []
 return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]

def main():
 review={}
 for r in receipts(ROOT): review.setdefault(identity(r),[]).append(r)
 passes=load_passes()
 public={}
 for p in [*ROOT.glob('DDTP-*-public-check.jsonl'), ROOT/'DDTP-archive-publication-checks.jsonl']:
  for r in lines(p):
   if r.get('status')!='verified' or r.get('submitted') is not True: continue
   try: stamp=datetime.fromisoformat(r['timestamp_utc']).timestamp()
   except (ValueError,TypeError,KeyError): continue
   key=(identity(r),r.get('description_id'))
   public[key]=max(public.get(key,0),stamp)
 # Terminal readbacks bind the source, candidate and description ID directly.
 for r in lines(ROOT/'DDTP-terminal-public-readbacks.jsonl'):
  if (r.get('status')!='verified' or not isinstance(r.get('checked_at'),(int,float))
      or not r.get('description_id')
      or r.get('url')!=f"https://ddtp.debian.org/ddt.cgi?desc_id={r['description_id']}&language=sv"):
   continue
  key=(identity(r),r['description_id'])
  public[key]=max(public.get(key,0),r['checked_at'])
 saved={}
 for p in ROOT.glob('DDTP-targeted-live-priority-*.jsonl'):
  if not re.fullmatch(r'DDTP-targeted-live-priority-\d{3}\.jsonl',p.name): continue
  batch=p.with_suffix('.json')
  if not batch.exists(): continue
  proposals={r['package']:r for r in json.loads(batch.read_text())}
  for receipt in lines(p):
   row=proposals.get(receipt.get('package'))
   if (not row or receipt.get('status')!='saved' or receipt.get('owner_after')!='yeager'
       or sha(row['original_short'],row['original_long'])!=receipt.get('source_sha256')
       or candidate_sha(row)!=receipt.get('candidate_sha256') or not row.get('description_id')):
    continue
   key=(row['package'],row['source_sha256'],candidate_sha(row))
   if receipt.get('timestamp',0)>saved.get(key,{}).get('timestamp',0):
    saved[key]=dict(receipt,description_id=row['description_id'],row=row)
 from ddtp_current_submitted_revisions import current_submitted_index
 current_records,current_rows=current_submitted_index(ROOT)
 records, archive=current_records,current_rows
 for n,r in archive.items():
  receipt=records[n]
  key=(n,r['source_sha256'],candidate_sha(r))
  if ((receipt.get('status')=='saved_verified' or
       (receipt.get('status')=='observed_live_verified'
        and receipt.get('owner_after')=='yeager' and receipt.get('readback_at',0)>0))
      and receipt.get('description_id')
      and sha(r['original_short'],r['original_long'])==key[1]):
   saved.setdefault(key,dict(receipt, row=r))
   saved[key]['row']=r
 model_checks={}
 for r in lines(ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'):
  model_checks.setdefault(identity(r),[]).append(r)
 saved={k:v for k,v in saved.items() if k[0] in current_rows
        and current_rows[k[0]]['source_sha256']==k[1]
        and candidate_sha(current_rows[k[0]])==k[2]
        and current_records[k[0]]['description_id']==v['description_id']}
 chains=[]; verified=[]; pending=[]
 for key,s in saved.items():
  chain=chain_for(key,review.get(key,[]),float('inf'),passes,require_human_attestation=False)
  if not chain or s.get('timestamp',float('inf'))>chain[0]['timestamp']: continue
  if chain[-1].get('description_id')!=s['description_id']: continue
  row=s.get('row')
  if row and chain[0].get('review_method')=='local_model_source_comparison':
   from ddtp_write_gate import documented_model_comparison_valid
   checks=[r for r in model_checks.get(key,[])
           if r.get('timestamp',float('inf'))<=chain[0]['timestamp']]
   if not documented_model_comparison_valid(checks,'malin',row): continue
  if row and any(not account_pass(passes,a,row,key[2],before=chain[i]['timestamp'])
                 for i,a in ((1,'axel'),(2,'alma'))
                 if chain[i].get('review_method')=='local_model_source_comparison'): continue
  chains.append(key)
  if public.get((key,s['description_id']),0)>=chain[-1]['timestamp']: verified.append(key)
  else: pending.append(dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
                            description_id=s['description_id'],reviewed_at=chain[-1]['timestamp']))
 result=dict(checked_at=time.time(),scope='recorded submitted revisions, ordered DDTSS accounts; assistant/model reviews are not independent human reviews',
             saved_exact=len(saved),ordered_account_chains=len(chains),
             public_exact_after_chain=len(verified),awaiting_public=pending,verified_keys=verified)
 write_json(ROOT/'DDTP-assistant-chain-audit.json',result)
 from ddtp_chain_publication_reconciliation import main as reconcile_publication
 reconcile_publication()
 print({k:v for k,v in result.items() if k not in ('verified_keys','awaiting_public')})
if __name__=='__main__':main()
