#!/usr/bin/env python3
"""Archive scoped historical correction recovery, QA and local intake evidence."""
import fcntl,hashlib,shutil,tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT,REPO,git,run,sync_archive,push
rel=Path('Debian-DDTP/workflow-evidence/20270102-recovered-held-438')
with (REPO/'.ddtp-archive-publisher.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX);sync_archive()
 if (REPO/rel).exists():raise SystemExit('already archived')
 with tempfile.TemporaryDirectory(dir=ROOT/'.ddtp-archive-tmp') as tmp:
  out=Path(tmp)/'snapshot';out.mkdir()
  files=[ROOT/'archive_offline_review_438.py',*ROOT.glob('DDTP-recovered-held-438*'),
         ROOT/'DDTP-manual-hold-review-151-evidence.json',ROOT/'DDTP-manual-hold-review-159-evidence.json']
  for p in files:
   if p.is_file():shutil.copy2(p,out/p.name)
  (out/'README.md').write_text('# Recovered held drafts 438\n\nTwo exact previously compared local candidates were rebound to current signed source and five-tool QA and queued locally. Prior live holds were excluded. No account approval or live submission is asserted.\n')
  (out/'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir())))
  run('gitleaks','dir',out,'--no-banner','--redact')
  (REPO/rel).parent.mkdir(parents=True,exist_ok=True);shutil.copytree(out,REPO/rel)
 git('add','--sparse',rel.as_posix());git('commit','-m','Archive recovered DDTP local drafts 438');push()
