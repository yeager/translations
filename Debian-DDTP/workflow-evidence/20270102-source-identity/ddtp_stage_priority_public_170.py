#!/usr/bin/env python3
"""Stage exact public-source-matched assistant drafts using the standard QA gate."""
import fcntl,hashlib,json,time
from pathlib import Path
from ddtp_offline_review import SPOOL
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_workbench_semantic_stage import ROOT,stage,source_held,EVIDENCE
from ddtp_send_parallel import validate

NOTES={'docutils-common': 'Compared reStructuredText markup and parsing, in-line Python docstrings, standalone and web documents, all output formats, and data/configuration files.'}

def main():
 idx=package_index();sv=signed_pairs()
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  seen={r['package'] for r in json.loads(EVIDENCE.read_text())}
  ids=json.loads((ROOT/'DDTP-priority-public-ids-170.json').read_text())
  accepted=[]
  for n in (170,):
   ev=json.loads((ROOT/f'DDTP-manual-hold-review-{n}-evidence.json').read_text())
   batch=SPOOL/ev['batch'];qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
   assert hashlib.sha256(batch.read_bytes()).hexdigest()==ev['batch_sha256']==qa['batch_sha256']
   checks={r['package']:r for r in qa['rows']}
   for item in json.loads(batch.read_text()):
    name=item['package'];src=sha(item['original_short'],item['original_long']);cand=candidate_sha(item);md5=item['description_md5']
    found=next((x for x in ids if x['package']==name and x['source_sha256']==src and x['candidate_sha256']==cand and x['outcome']=='matched' and not x['live_published']),None)
    if not found or name in seen:continue
    q=checks[name]
    assert q['source_sha256']==src and q['candidate_sha256']==cand and q['all_five_reports_current'] and not q['lint_errors']
    assert md5 in idx.get(name,set()) and md5 not in sv and found['description_md5']==md5
    row=dict(item,description_id=found['description_id'],live_source_checked=True,second_pass_checked=False)
    if source_held(row):continue
    validate(row)
    entry=dict(package=name,source_sha256=src,candidate_sha256=cand,item=row,
               status='local_assistant_compared',protocol=None,independent_account_review=False,
               manual_note=NOTES[name]+' Local assistant source comparison; no independent account review.',
               compared_at=time.time())
    accepted.append((row,entry))
  if accepted:stage(accepted)
  print('Eligible exact public matches staged',len(accepted),flush=True)
if __name__=='__main__':main()
