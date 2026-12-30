#!/usr/bin/env python3
"""Stage a newly active description after exact source and old receipt checks."""
import fcntl,json,subprocess,sys,tempfile,os,shutil,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
r=next(r for r in json.loads((root/'DDTP-ranked-curated-024.json').read_text()) if r['package']=='librelp0')
proof=json.loads((root/'DDTP-librelp-public-preflight-025.json').read_text())
pending=json.loads((root/'DDTP-librelp-live-preflight-025.json').read_text())
records,old=current_submitted_index(root)
prior=records[r['package']]
assert prior['status']=='saved_verified' and prior['source_sha256']!=r['source_sha256']
assert prior['description_id']!=r['description_id']==proof['description_id']
assert proof['source_current'] and not proof['published'] and proof['source_sha256']==r['source_sha256']
assert not pending['pending'] and abs(time.time()-proof['checked_at'])<86400
validate(r)
assert not issues(r) and not structure_issues(r['original_long'],r['candidate_long'])
with (root/'.ddtp-independent-evidence.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 manifest=root/'DDTP-archive-replacements.json'
 changes=json.loads(manifest.read_text())
 if r['package'] in changes:raise ValueError('Existing replacement requires reconciliation')
 with tempfile.TemporaryDirectory(prefix='ddtp-changed-source-') as tmp:
  for i in range(747,100000):
   batch=root/f'DDTP-archive-yeager-reviewed-{i:03d}.json'
   try:
    with batch.open('x') as reserved:reserved.write('[]\n')
    break
   except FileExistsError:continue
  stage=Path(tmp)/batch.name
  write_json(stage,[r])
  subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=root)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['all_five_reports_current']==1 and not qa['lint_errors']
  evidence=root/'DDTP-separate-language-reviews.json'
  reviews=[x for x in json.loads(evidence.read_text()) if x['package']!=r['package']]
  reviews.append(dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
   batch=batch.name,review_method='local_assistant_source_comparison',review_note=r['review_note'],compared_at=time.time()))
  changes[r['package']]=dict(kind='changed_source_new_description',old_source_sha256=prior['source_sha256'],
   old_candidate_sha256=prior['candidate_sha256'],old_description_id=prior['description_id'],
   new_description_id=r['description_id'],source_sha256=r['source_sha256'],
   new_candidate_sha256=candidate_sha(r),note='New active description adds the shared-library paragraph; live source verified, unpublished and not pending.')
  write_json(evidence,reviews);write_json(manifest,changes)
  for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
   fd,temp=__import__('tempfile').mkstemp(dir=root,prefix='.'+path.name+'.')
   os.close(fd);shutil.copyfile(path,temp);os.replace(temp,root/path.name)
print('Staged',batch.name)
