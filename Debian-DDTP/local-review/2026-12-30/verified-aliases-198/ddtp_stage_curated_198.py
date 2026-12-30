#!/usr/bin/env python3
"""Stage source-compared drafts without duplicating existing archive batches."""
import fcntl,json,os,shutil,subprocess,sys,tempfile,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_batch_paths import archive_batches
root=Path(__file__).resolve().parent
with (root/'.ddtp-stage-curated.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 seen={r['package'] for p in archive_batches(root) for r in json.loads(p.read_text())}
 from ddtp_current_submitted_revisions import current_submitted_index
 from ddtp_signed_published_sources import published_sources, is_published, recent_live_published
 submitted,_=current_submitted_index(root)
 published=published_sources()
 live=recent_live_published()
 seen.update(submitted)
 rows=[]
 for r in json.loads((root/'DDTP-ranked-curated-198.json').read_text()):
  if r['package'] in seen or is_published(r,published) or (r['package'],r['source_sha256']) in live:continue
  validate(r)
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  assert r['review_stage']=='yeager_local' and r['review_note'] and r['live_source_checked']
  assert not requires_scope_review(r['original_short'],r['original_long'])
  assert not RISK.search(r['original_short']+' '+r['original_long'])
  assert not structure_issues(r['original_long'],r['candidate_long']) and not issues(r)
  rows.append(r)
 if not rows:raise SystemExit('No new rows')
 with tempfile.TemporaryDirectory(prefix='ddtp-curated-198-') as tmp:
  for i in range(741,100000):
   batch=root/f'DDTP-archive-yeager-reviewed-{i:03d}.json'
   try:
    with batch.open('x') as reserved:reserved.write('[]\n')
    break
   except FileExistsError:continue
  stage=Path(tmp)/batch.name
  write_json(stage,rows)
  subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=root)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
  with (root/'.ddtp-independent-evidence.lock').open('a') as elock:
   fcntl.flock(elock,fcntl.LOCK_EX)
   ep=root/'DDTP-separate-language-reviews.json'
   evidence=json.loads(ep.read_text())
   names={r['package'] for r in rows}
   evidence=[e for e in evidence if e['package'] not in names]
   for r in rows:
    evidence.append(dict(package=r['package'],source_sha256=r['source_sha256'],
     candidate_sha256=candidate_sha(r),batch=batch.name,review_method='local_assistant_source_comparison',
     review_note=r['review_note'],compared_at=time.time()))
   write_json(ep,evidence)
  for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
   fd,temp=tempfile.mkstemp(dir=root,prefix='.'+path.name+'.')
   os.close(fd);shutil.copyfile(path,temp);os.replace(temp,root/path.name)
 print('Staged',len(rows),'source-compared drafts in',batch.name)
