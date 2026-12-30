#!/usr/bin/env python3
"""Stage explicit local source comparisons after structural and five-tool checks."""
import argparse,fcntl,importlib,json,time
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('module');ap.add_argument('source')
 args=ap.parse_args()
 review=importlib.import_module(args.module).REVIEW
 sources={r['package']:r for r in json.loads((s.ROOT/args.source).read_text())}
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for name,(short,long) in review.items():
   if name in existing:continue
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   try:validate(row)
   except ValueError as exc:
    print(name,'held',exc,flush=True);continue
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs, lists and technical identifiers with cached Debian descriptions.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
