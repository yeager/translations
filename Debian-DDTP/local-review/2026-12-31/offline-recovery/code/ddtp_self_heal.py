#!/usr/bin/env python3
"""Retry failed, explicitly safe DDTP oneshots with bounded backoff."""
import fcntl,json,subprocess,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
STATE=ROOT/'DDTP-self-heal-status.json'
UNITS=('ddtp-reviewed-publisher.service','ddtp-correction-archive.service',
       'ddtp-review-receipt-archive.service','ddtp-public-readback-archive.service','ddtp-offline-prepare.service',
       'ddtp-offline-model.service','ddtp-offline-promote.service')

def systemctl(*args):
 try:
  return subprocess.run(['systemctl','--user',*args],capture_output=True,text=True,timeout=30)
 except (OSError,subprocess.TimeoutExpired):
  return subprocess.CompletedProcess(args,1,'','systemctl unavailable')

def main():
 with (ROOT/'.ddtp-self-heal.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  try:
   previous=json.loads(STATE.read_text()) if STATE.exists() else {}
  except (ValueError,OSError):
   print('Recovery state unreadable; rebuilding from systemd',flush=True)
   previous={}
  now=time.time(); result={}
  for unit in UNITS:
   query=systemctl('show',unit,'-p','ActiveState','-p','Result')
   if query.returncode:
    result[unit]=dict(state='query_error')
    continue
   props=dict(line.split('=',1) for line in query.stdout.splitlines() if '=' in line)
   state=props.get('ActiveState')
   old=previous.get(unit,{})
   if state!='failed':
    result[unit]=dict(state=state,attempts=old.get('attempts',0) if state=='activating' else 0,
                      retry_after=old.get('retry_after',0) if state=='activating' else 0)
    continue
   attempts=old.get('attempts',0)
   retry=old.get('retry_after',0)
   if now>=retry:
    action=systemctl('start','--no-block',unit)
    attempts+=1
    retry=now+min(3600,300*2**min(attempts-1,4))
    print(unit,'retry requested' if action.returncode==0 else 'retry failed',flush=True)
   result[unit]=dict(state='failed',reason=props.get('Result'),attempts=attempts,retry_after=retry)
  write_json(STATE,result)
if __name__=='__main__':main()
