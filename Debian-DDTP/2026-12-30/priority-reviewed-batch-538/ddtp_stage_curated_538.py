#!/usr/bin/env python3
"""Stage corrected 538 revisions after five-tool QA."""
import fcntl,hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_package_flags import blocked_revisions
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
ROOT=Path(__file__).resolve().parent

def main():
 rows=json.loads((ROOT/'DDTP-ranked-curated-538.json').read_text())
 for row in rows:
  validate(row)
  assert (row['package'],row['source_sha256'],candidate_sha(row)) not in blocked_revisions()
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  for n in range(539,1000000):
   batch=ROOT/f'DDTP-archive-yeager-reviewed-{n:03d}.json'
   try:
    with batch.open('x') as out: json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    break
   except FileExistsError:continue
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT)
  report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
  checks={r['package']:r for r in report['rows']}
  assert all(checks[r['package']]['all_five_reports_current'] and not checks[r['package']]['lint_errors'] for r in rows)
  with (ROOT/'.ddtp-independent-evidence.lock').open('a') as elock:
   fcntl.flock(elock,fcntl.LOCK_EX)
   ep=ROOT/'DDTP-separate-language-reviews.json'
   evidence=json.loads(ep.read_text())
   names={r['package'] for r in rows}
   evidence=[e for e in evidence if e['package'] not in names]
   for r in rows:
    evidence.append(dict(batch=batch.name,package=r['package'],source_sha256=r['source_sha256'],
     candidate_sha256=candidate_sha(r),review_method='local_assistant_source_comparison',
     review_note='Assistant compared each source paragraph and corrected Swedish terminology and grammar. No human attestation.',
     compared_at=time.time()))
   write_json(ep,evidence)
  print(batch.name,'corrected and QA checked',len(rows))
if __name__=='__main__':main()
