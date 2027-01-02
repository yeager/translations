#!/usr/bin/env python3
"""Archive read-only public observations and separate semantic findings."""
import fcntl,hashlib,shutil,tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT,REPO,git,run,push,sync_archive
FILES=('DDTP-advisory-next-public-observations-011.jsonl','DDTP-advisory-next-semantic-findings-011.json',
       'ddtp_observe_advisory_next_011.py','ddtp_record_advisory_next_011_semantics.py')
def main():
 with (REPO/'.ddtp-archive-publisher.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX);sync_archive()
  with tempfile.TemporaryDirectory(prefix='ddtp-advisory-public-') as tmp:
   out=Path(tmp)/'snapshot';out.mkdir()
   for name in FILES:shutil.copy2(ROOT/name,out/name)
   (out/'README.md').write_text('# Advisory next 011 public comparisons\n\nRead-only public observations and separate source comparisons. No DDTSS submissions, account approvals or human signoffs are asserted. Public text is not proof of ownership or approval.\n')
   (out/'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir())))
   run('gitleaks','dir',out,'--no-banner','--redact')
   token=hashlib.sha256((out/'manifest.sha256').read_bytes()).hexdigest()[:16]
   rel=Path('Debian-DDTP/public-readbacks')/token
   (REPO/rel).parent.mkdir(parents=True,exist_ok=True)
   if (REPO/rel).exists():raise ValueError('Archive already exists')
   shutil.copytree(out,REPO/rel)
  git('add','--sparse',rel.as_posix())
  git('commit','-m','Archive DDTP public readbacks '+token);push()
 print('Archived',rel,flush=True)
if __name__=='__main__':main()
