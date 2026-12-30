#!/usr/bin/env python3
"""Stage source-compared drafts with current five-tool QA and revision evidence."""
import argparse,fcntl,hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_package_flags import blocked_revisions
ROOT=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('input',type=Path)
 args=ap.parse_args()
 rows=json.loads(args.input.read_text())
 blocked=blocked_revisions()
 for r in rows:
  validate(r)
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  assert r.get('live_source_checked') and r.get('second_pass_checked')
  assert not requires_scope_review(r['original_short'],r['original_long'])
  assert not RISK.search(r['original_short']+' '+r['original_long'])
  assert not structure_issues(r['original_long'],r['candidate_long'])
  assert not issues(r)
  assert (r['package'],r['source_sha256'],candidate_sha(r)) not in blocked
 assert len({r['package'] for r in rows})==len(rows) and rows
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  ep=ROOT/'DDTP-separate-language-reviews.json'
  with (ROOT/'.ddtp-independent-evidence.lock').open('a') as elock:
   fcntl.flock(elock,fcntl.LOCK_EX)
   evidence=json.loads(ep.read_text())
   existing={(e['package'],e['source_sha256'],e['candidate_sha256']) for e in evidence}
   rows=[r for r in rows if (r['package'],r['source_sha256'],candidate_sha(r)) not in existing]
   if not rows: print('Already staged');return
   for n in range(540,1000000):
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
   for r in rows:
    evidence.append(dict(batch=batch.name,package=r['package'],source_sha256=r['source_sha256'],
     candidate_sha256=candidate_sha(r),review_method='local_assistant_source_comparison',
     review_note=r['review_note'],compared_at=time.time()))
   write_json(ep,evidence)
  print(batch.name,'source compared and QA checked',len(rows))
if __name__=='__main__':main()
