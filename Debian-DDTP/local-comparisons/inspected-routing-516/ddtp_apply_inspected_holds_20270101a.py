#!/usr/bin/env python3
"""Drain inspected revisions after the source comparison service succeeds."""
import subprocess,sys,time
from pathlib import Path
from ddtp_resolve_inspected_holds_20270101a import NOTES,ROOT
def main():
 unit='ddtp-inspected-holds-20270101a.service'
 while True:
  r=subprocess.run(['systemctl','--user','show',unit,'-p','ActiveState','--value'],capture_output=True,text=True)
  if r.stdout.strip() not in ('activating','active','deactivating'):break
  time.sleep(10)
 r=subprocess.run(['systemctl','--user','show',unit,'-p','Result','--value'],capture_output=True,text=True)
 if r.stdout.strip()!='success':raise RuntimeError('Source comparison service failed')
 for name in NOTES:
  subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_malin_model_worker.py'),
                  '--package',name,'--limit','1'],check=True,cwd=ROOT)
if __name__=='__main__':main()
