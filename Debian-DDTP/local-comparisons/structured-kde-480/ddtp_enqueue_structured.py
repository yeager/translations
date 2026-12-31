#!/usr/bin/env python3
"""Queue hash-bound structured drafts for semantic review, never for submission."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_offline_fallback import signed_rows
from ddtp_offline_review import ROOT,SPOOL,connect,used_revisions,structured_target,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('batch',nargs='?',type=Path,default=ROOT/'DDTP-structured-reviewed-477.json')
 batch=ap.parse_args().batch
 report=batch.with_name(batch.stem+'-alla-granskningar.json')
 raw=batch.read_bytes()
 qa=json.loads(report.read_text())
 if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
 checks={q['package']:q for q in qa['rows']}
 verify_indexes()
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 published={md for md,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
 sources={(r['package'],r['source_sha256']):r for r in signed_rows(ROOT)}
 db=connect()
 try:
  with (SPOOL/'worker-prepare-qa.lock').open('a') as lock:
   try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError:print('Preparation busy');return
   used=used_revisions(db,release)
   for row in json.loads(raw):
    n=row['package'];s=row['source_sha256'];c=candidate_sha(row)
    original=sources.get((n,s));q=checks.get(n,{})
    if (not original or original['description_md5'] in published or (n,s) in used
        or original['original_short']!=row['original_short']
        or original['original_long']!=row['original_long']
        or structured_target(row)!=row['candidate_long']
        or row['local_short']!=row['candidate_short']
        or not q.get('all_five_reports_current') or q.get('lint_errors')
        or q.get('source_sha256')!=s or q.get('candidate_sha256')!=c
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(row['original_short']+' '+row['original_long'])
        or source_held(row) or triage(row)['issues']):
     print(n,'not eligible');continue
    item=dict(row,language_checked=False,second_pass_checked=False,live_source_checked=False,
              advisory_only=True,signed_release_sha256=release,structured_list_source_bound=True)
    validate(dict(item,language_checked=True))  # Format validation only.
    with db:
     db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)',
      (n,s,c,row['popcon_rank'],release,json.dumps(item,ensure_ascii=False),'model_pending',
       json.dumps(dict(qa_report=report.name,format_checked=True,semantic_review_pending=True))))
    print(n,'queued for semantic comparison',flush=True)
 finally:db.close()
if __name__=='__main__':main()
