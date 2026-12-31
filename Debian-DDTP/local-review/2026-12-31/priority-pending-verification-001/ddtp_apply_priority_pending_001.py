#!/usr/bin/env python3
"""Correct only unchanged, unreviewed Yeager-owned priority revisions."""
import fcntl, hashlib, json, time
from pathlib import Path
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,sha,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-priority-pending-proposals-001.json'
ORIGINAL=ROOT/'DDTP-priority-pending-comparison-001.json'
JOURNAL=ROOT/'DDTP-priority-pending-owner-corrections-001.jsonl'

def main():
 with (ROOT/'.ddtp-priority-pending-owner-001.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  raw=BATCH.read_bytes()
  qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
  if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
  checks={r['package']:r for r in qa['rows']}
  originals={r['package']:r for r in json.loads(ORIGINAL.read_text())}
  history=[json.loads(l) for l in JOURNAL.read_text().splitlines()] if JOURNAL.exists() else []
  attempted={r['package'] for r in history}
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Verified Yeager session required')
  for row in json.loads(raw):
   name=row['package']
   if name in attempted:continue
   old=originals[name];q=checks[name]
   r=dict(row,language_checked=True,translation_sha256=old['candidate_sha256'])
   validate(r)
   if (old['comparison']!='needs_correction' or old['source_sha256']!=r['source_sha256']
       or candidate_sha(r)!=q['candidate_sha256'] or not q['all_five_reports_current']
       or q['lint_errors'] or structure_issues(r['original_long'],r['candidate_long'])):
    raise ValueError(name+': QA or revision mismatch')
   base=dict(package=name,source_sha256=r['source_sha256'],
             old_sha256=r['translation_sha256'],candidate_sha256=candidate_sha(r))
   append(JOURNAL,dict(base,status='attempt_started',timestamp=time.time()))
   try:
    result=correct_one(client,'yeager',r,owner_edit=True,initial_only=True,expected_owner='yeager')
    append(JOURNAL,dict(base,**result,timestamp=time.time()))
    print(name,result['status'],flush=True)
   except ValueError as exc:
    append(JOURNAL,dict(base,status='preflight_or_write_rejected',reason=str(exc),timestamp=time.time()))
    print(name,'rejected',str(exc),flush=True)
   except Exception as exc:
    append(JOURNAL,dict(base,status='needs_reconciliation',reason=str(exc)[:300],timestamp=time.time()))
    raise
   time.sleep(15)
if __name__=='__main__':main()
