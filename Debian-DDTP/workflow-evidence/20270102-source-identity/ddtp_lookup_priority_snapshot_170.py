#!/usr/bin/env python3
"""Read-only public DDTP ID matching for exact locally QA-checked source drafts."""
import hashlib,json,time
from pathlib import Path
from ddtp_offline_live_lookup import lookup, LookupDeferred
from ddtp_send_parallel import DescriptionUnavailable,validate
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_offline_review import SPOOL

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'DDTP-priority-public-ids-170.json'
def main():
 idx=package_index();sv=signed_pairs();rows=[]
 if OUT.exists():rows=json.loads(OUT.read_text())
 for n in (170,):
  ev=json.loads((ROOT/f'DDTP-manual-hold-review-{n}-evidence.json').read_text())
  batch=SPOOL/ev['batch'];qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert hashlib.sha256(batch.read_bytes()).hexdigest()==ev['batch_sha256']==qa['batch_sha256']
  checks={r['package']:r for r in qa['rows']}
  for r in json.loads(batch.read_text()):
   name=r['package'];src=sha(r['original_short'],r['original_long']);cand=candidate_sha(r);md5=r['description_md5']
   assert checks[name]['source_sha256']==src and checks[name]['candidate_sha256']==cand
   assert checks[name]['all_five_reports_current'] and not checks[name]['lint_errors']
   assert md5 in idx.get(name,set()) and md5 not in sv
   if any(x['package']==name and x['source_sha256']==src and x['candidate_sha256']==cand and x['outcome']=='matched' for x in rows):continue
   entry=dict(r)
   if name=='docutils-common':entry['description_id']=85646
   
   try:
    desc,published=lookup(entry,delay=8,max_ids=3)
    outcome='already_translated_live' if published else 'matched'
    row=dict(package=name,source_sha256=src,candidate_sha256=cand,description_md5=md5,
             description_id=desc,live_published=published,outcome=outcome,checked_at=time.time(),snapshot=n)
   except (LookupDeferred,DescriptionUnavailable,OSError) as exc:
    row=dict(package=name,source_sha256=src,candidate_sha256=cand,description_md5=md5,
             outcome=type(exc).__name__,checked_at=time.time(),snapshot=n)
   rows=[x for x in rows if x['package']!=name]+[row]
   tmp=OUT.with_suffix('.tmp');tmp.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');tmp.replace(OUT)
   print(name,row['outcome'],row.get('description_id'),flush=True)
if __name__=='__main__':main()
