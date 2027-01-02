#!/usr/bin/env python3
"""Stage and promote two exactly compared signed corrections to the guarded queue."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_model_account_review import segments
ROOT=Path(__file__).resolve().parent
STAGE=ROOT/'.ddtp-signed-stage-037'
NAME='DDTP-signed-qa-fixes-037'
RELEASE='3305436cdcfbc3149affcc1c3712a06357c11a88790335e4e0fe9529539a6874'
INVENTORY={'libglib2.0-0t64':'001','python3-websockets':'022'}
def digest(raw):return hashlib.sha256(raw).hexdigest()
def dump(path,obj):
 with path.open('x') as out:json.dump(obj,out,ensure_ascii=False,indent=2);out.write('\n')
def main():
 STAGE.mkdir(exist_ok=False)
 batchraw=(ROOT/'DDTP-signed-present-corrections-001.json').read_bytes()
 batch=json.loads(batchraw)
 pre=json.loads((ROOT/'DDTP-signed-present-corrections-001-public-preflight.json').read_text())
 assert pre['batch_sha256']==digest(batchraw)
 observations={r['package']:r for r in pre['rows']}
 proof={r['package']:r for r in json.loads((ROOT/'DDTP-signed-present-corrections-001-evidence.json').read_text())}
 compraw=(ROOT/'DDTP-signed-present-corrections-001-local-comparison.json').read_bytes()
 comp=json.loads(compraw)
 assert comp['batch_sha256']==digest(batchraw)
 compared={r['package']:r for r in comp['rows']}
 rows=[];comparisons=[]
 for r in batch:
  name=r['package']
  if name not in INVENTORY:continue
  p=proof[name];o=observations[name];c=compared[name]
  source=sha(r['original_short'],r['original_long']);candidate=candidate_sha(r)
  if (o['state']!='signed_exact_no_pending_observed' or o['source_sha256']!=source
      or o['candidate_sha256']!=candidate or o['signed_candidate_sha256']!=p['previous_sha256']
      or p['source_sha256']!=source or p['candidate_sha256']!=candidate
      or c['source_sha256']!=source or c['candidate_sha256']!=candidate or c['status']!='compared'):
   raise ValueError('Evidence mismatch '+name)
  for key in ('first','second'):
   parts=c[key]
   if len(parts)!=len(segments(r)) or any(x.get('index')!=i or x.get('verdict')!='equivalent' or not x.get('reason') for i,x in enumerate(parts)):
    raise ValueError('Incomplete comparison '+name)
  invname='DDTP-signed-qa-inventory-'+INVENTORY[name]+'.json'
  invraw=(ROOT/'.ddtp-signed-qa'/RELEASE/invname).read_bytes()
  old=next(x for x in json.loads(invraw) if x['package']==name and x['description_md5']==r['description_md5'])
  if old['source_sha256']!=source or candidate_sha(old)!=p['previous_sha256']:
   raise ValueError('Signed inventory mismatch '+name)
  row=dict(r,language_checked=True,second_pass_checked=True,signed_source_checked=True,live_source_checked=True,
    release_sha256=RELEASE,description_id=o['matched_description_id'],signed_inventory=invname,
    signed_inventory_sha256=digest(invraw),signed_previous_sha256=p['previous_sha256'],
    previous_sha256=p['previous_sha256'],review_note='; '.join(a+' → '+b for a,b in p['changes']))
  rows.append(row)
  comparisons.append(dict(c,origin=NAME+'.json',item=row,comparison_source_batch_sha256=comp['batch_sha256'],
    comparison_source_evidence_sha256=digest(compraw)))
 assert len(rows)==len(INVENTORY)
 dump(STAGE/(NAME+'.json'),rows)
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(STAGE/(NAME+'.json'))],check=True,cwd=ROOT)
 newraw=(STAGE/(NAME+'.json')).read_bytes()
 qa=json.loads((STAGE/(NAME+'-alla-granskningar.json')).read_text())
 assert qa['batch_sha256']==digest(newraw)
 assert all(r['all_five_reports_current'] and not r['lint_errors'] and not r['lint_warnings'] for r in qa['rows'])
 dump(STAGE/(NAME+'-semantic.json'),dict(batch_sha256=digest(newraw),model=comp['model'],advisory_only=True,rows=comparisons))
 dump(STAGE/(NAME+'-public-proof.json'),dict(original_batch_sha256=digest(batchraw),staged_batch_sha256=digest(newraw),
     observations=[observations[n] for n in INVENTORY],comparison_sha256=digest(compraw)))
 # Promote the main batch last so the queue sees complete, bound evidence.
 for p in STAGE.iterdir():
  if p.name==NAME+'.json':continue
  dest=ROOT/p.name
  if dest.exists():raise FileExistsError(dest)
  os.replace(p,dest)
 os.rename(STAGE/(NAME+'.json'),ROOT/(NAME+'.json'))
 print('Promoted',len(rows),NAME)
if __name__=='__main__':main()
