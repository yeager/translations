#!/usr/bin/env python3
"""Refresh unstated drafts whose source wrapping changed but description ID did not."""
import fcntl,json,subprocess,sys,tempfile,os,shutil,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_batch_paths import archive_batches
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import normalized,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
names={'libkf5itemviews-dev','kirigami2-dev','libkf6package-dev','libkf5package-dev'}
new={r['package']:r for r in json.loads((root/'DDTP-ranked-curated-024.json').read_text()) if r['package'] in names}
journal=root/'DDTP-archive-yeager-submissions.jsonl'
attempted={r['package'] for line in journal.read_text().splitlines() if (r:=json.loads(line))}
old={}
for p in archive_batches(root):
 for r in json.loads(p.read_text()):
  if r['package'] in names:old[r['package']]=(p,r)
assert set(old)==set(new)==names and not (names & attempted)
for n,r in new.items():
 _,previous=old[n]
 assert previous['description_id']==r['description_id']
 assert previous['source_sha256']!=r['source_sha256']
 assert normalized(previous['original_short'])==normalized(r['original_short'])
 assert normalized(previous['original_long'])==normalized(r['original_long'])
 validate(r);assert not structure_issues(r['original_long'],r['candidate_long']) and not issues(r)
with (root/'.ddtp-independent-evidence.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 manifest=root/'DDTP-archive-replacements.json'; changes=json.loads(manifest.read_text())
 evidence=root/'DDTP-separate-language-reviews.json'; reviews=json.loads(evidence.read_text())
 assert not (names & set(changes))
 with tempfile.TemporaryDirectory(prefix='ddtp-format-refresh-') as tmp:
  for i in range(748,100000):
   batch=root/f'DDTP-archive-yeager-reviewed-{i:03d}.json'
   try:
    with batch.open('x') as reserved:reserved.write('[]\n')
    break
   except FileExistsError:continue
  stage=Path(tmp)/batch.name
  write_json(stage,list(new.values()))
  subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=root)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['all_five_reports_current']==len(new) and not qa['lint_errors']
  reviews=[x for x in reviews if x['package'] not in names]
  for n,r in new.items():
   p,previous=old[n]
   changes[n]=dict(old_batch=p.name,old_source_sha256=previous['source_sha256'],
    old_candidate_sha256=candidate_sha(previous),source_sha256=r['source_sha256'],
    new_candidate_sha256=candidate_sha(r),note='Same description ID and normalized English source; refreshed exact source binding before any submission.')
   reviews.append(dict(package=n,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
    batch=batch.name,review_method='local_assistant_source_comparison',review_note=r['review_note'],compared_at=time.time()))
  write_json(evidence,reviews);write_json(manifest,changes)
  for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
   fd,temp=tempfile.mkstemp(dir=root,prefix='.'+path.name+'.')
   os.close(fd);shutil.copyfile(path,temp);os.replace(temp,root/path.name)
print('Refreshed',len(new),batch.name)
