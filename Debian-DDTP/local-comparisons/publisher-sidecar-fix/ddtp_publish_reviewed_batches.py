#!/usr/bin/env python3
"""Archive complete, hash-verified DDTP batches to the translations repository."""
import fcntl
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path
from ddtp_batch_paths import archive_batches

ROOT=Path(__file__).resolve().parent
REPO=Path.home()/'.local/share/ddtp-translations-archive'
PREFIX='Archive DDTP reviewed batch '
KNOWN_PREFIXES=(PREFIX,'Archive DDTP live QA scheduling ','Archive DDTP terminology snapshot fix ','Archive DDTP warning gate and live audit ','Archive DDTP paragraph memory reuse ','Archive DDTP local memory evidence ','Archive DDTP live review gate ','Archive DDTP adoption evidence ','Archive DDTP independent review evidence ','Archive DDTP review scheduling fix ','Archive DDTP review supplement ','Archive DDTP provenance correction ','Archive DDTP manual 369c 370c ','Archive DDTP review metadata gate ','Archive DDTP manual comparison supplement ','Archive DDTP bound review importer ','Archive DDTP reviewed memory guards ','Archive DDTP staged alias retirement ','Archive DDTP scoped manual corrections ','Archive DDTP local recovery ','Archive DDTP queue atomic recovery ','Archive DDTP model queue contention ','Archive DDTP binary index recovery ','Archive DDTP journal recovery ','Archive DDTP local comparisons ','Archive five-tool evidence for DDTP public audit ',
                'Archive DDTP offline QA ','Archive DDTP public readbacks ','Archive DDTP review batch ',
                'Archive DDTP superseded revision guard ', 'Archive DDTP preflight queue efficiency ')

def run(*args,check=True):
 return subprocess.run(list(map(str,args)),cwd=ROOT,text=True,stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE,check=check)

def git(*args,check=True):
 return run('git','-C',REPO,*args,check=check)

def push():
 for attempt in range(12):
  result=git('fetch','origin','+refs/heads/main:refs/remotes/origin/main',check=False)
  if result.returncode==0:
   git('rebase','origin/main')
   result=git('push','origin','HEAD:refs/heads/main',check=False)
   if result.returncode==0:return
  # Other publishers can advance main between fetch and push. Network
  # failures are also transient. Keep commits locally on persistent failure.
  message=result.stderr.lower()
  permanent=any(reason in message for reason in (
      'authentication failed','permission denied','repository not found',
      'could not read username','write access to repository not granted'))
  if permanent:
   raise RuntimeError('Archive authentication failed; local commit retained')
  if attempt>=2 and not any(reason in message for reason in (
      'non-fast-forward','fetch first','stale info','cannot lock ref','failed to update ref')):
   raise RuntimeError('Archive network or remote push failed after retries; local commit retained')
  if attempt < 11:time.sleep(min(0.5 * (attempt+1), 5))
 raise RuntimeError('Remote advanced repeatedly; local commit retained')

def sync_archive():
 """Resume only known DDTP archive commits while holding the repository lock."""
 if git('branch','--show-current').stdout.strip()!='main':
  raise RuntimeError('Archive checkout must be on main')
 # Other archive publishers may briefly be between add and commit.
 # Wait for a clean checkout without modifying their files or index.
 for attempt in range(6):
  if not git('status','--porcelain').stdout.strip():break
  if attempt<5:time.sleep(2)
 else:
  raise RuntimeError('Archive checkout has uncommitted changes')
 git('fetch','origin','main')
 ahead=git('log','origin/main..HEAD','--format=%H%x09%s').stdout.splitlines()
 for line in ahead:
  commit,subject=line.split('\t',1)
  paths=git('diff-tree','--no-commit-id','--name-only','-r',commit).stdout.splitlines()
  if not subject.startswith(KNOWN_PREFIXES) or not paths or any(
      not p.startswith('Debian-DDTP/') for p in paths):
   raise RuntimeError('Unrecognized archive commit; preserving local changes')
 if ahead:push()
 else:git('rebase','origin/main')

def main():
 with (REPO/'.ddtp-archive-publisher.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  sync_archive()
  receipts={}
  with (ROOT/'DDTP-archive-yeager-submissions.jsonl').open() as stream:
   for line in stream:
    try:r=json.loads(line)
    except ValueError:break
    if r.get('status')=='saved_verified':
     receipts[(r['package'],r.get('source_sha256'),r.get('candidate_sha256'))]=r
  from ddtp_queue_correct_worker import candidate_sha
  for batch in reversed(archive_batches(ROOT)):
   if not batch.with_name(batch.stem+'-alla-granskningar.json').is_file():
    continue  # A batch may still be awaiting its QA sidecars.
   rows=json.loads(batch.read_text())
   if not rows:continue
   matches=[receipts.get((r['package'],r['source_sha256'],candidate_sha(r))) for r in rows]
   if not all(matches):continue
   date=datetime.fromtimestamp(max(r['timestamp'] for r in matches)).date().isoformat()
   number=batch.stem.rsplit('-',1)[1]
   rel=Path('Debian-DDTP')/date/('reviewed-batch-'+number)
   if git('cat-file','-e','HEAD:'+rel.as_posix(),check=False).returncode==0:continue
   with tempfile.TemporaryDirectory(prefix='ddtp-publish-') as tmp:
    out=Path(tmp)/'batch'
    try:
     run(sys.executable,ROOT/'ddtp_export_reviewed_batch.py','--batch',number,'--output',out)
    except subprocess.CalledProcessError as exc:
     if 'Incomplete evidence:' in (exc.stderr or ''):
      print('Incomplete evidence for batch',number,flush=True);continue
     raise
    (out/'README.md').write_text('# DDTP reviewed batch '+number+'\n\n'
      'Exact revisions saved and read back from DDTSS. Local comparison and five-tool '
      'evidence are included. Independent approval and public publication are unverified.\n')
    files=sorted(p for p in out.iterdir() if p.is_file())
    (out/'manifest.sha256').write_text(''.join(
      hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
    subprocess.run(['sha256sum','--quiet','-c','manifest.sha256'],cwd=out,check=True)
    run('gitleaks','dir',out,'--no-banner','--redact')
    destination=REPO/rel
    destination.parent.mkdir(parents=True,exist_ok=True)
    shutil.copytree(out,destination)
   git('add','--sparse',rel.as_posix())
   git('commit','-m',PREFIX+number)
   push()
   print('Archived batch',number,'with',len(rows),'saved revisions',flush=True)
   return
  print('No additional complete batches',flush=True)

if __name__=='__main__':main()
