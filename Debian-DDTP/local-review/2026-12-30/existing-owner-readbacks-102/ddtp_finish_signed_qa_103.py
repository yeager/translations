#!/usr/bin/env python3
"""Resume signed QA until the current release is checked or superseded."""
import fcntl
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def main():
 release=hashlib.sha256((ROOT/'.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
 with (ROOT/'.ddtp-finish-signed-qa.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  while True:
   current=hashlib.sha256((ROOT/'.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
   if current!=release:
    print('Release changed; defer to current release scheduler',flush=True);return
   if subprocess.run(['systemctl','--user','is-active','--quiet','ddtp-signed-qa.service']).returncode==0:
    time.sleep(20);continue
   subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_signed_qa_worker.py'),'--batches','10'],
                  cwd=ROOT,check=True)
   status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
   if status['release_sha256']==release and status['tool_checked']==status['in_scope']:
    subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_signed_qa_triage.py')],cwd=ROOT,check=True)
    return
   time.sleep(20)
if __name__=='__main__':main()
