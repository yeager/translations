#!/usr/bin/env python3
"""Wait for complete comparison and preflight evidence before applying fixes."""
import json,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def active(unit):
 r=subprocess.run(['systemctl','--user','show',unit,'-p','ActiveState','--value'],capture_output=True,text=True)
 return r.stdout.strip() in ('active','activating','deactivating')
def main():
 deadline=time.monotonic()+5400
 while time.monotonic()<deadline:
  if not any(active('ddtp-signed-fixes-035-'+phase+'.service') for phase in ('compare','preflight')):
   try:
    a=json.loads((ROOT/'DDTP-signed-qa-fixes-035-semantic.json').read_text())['rows']
    b=json.loads((ROOT/'DDTP-signed-fixes-035-live-preflight.json').read_text())
    if len(a)==10 and len(b)==10:
     subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_apply_signed_qa_fixes_035.py')],check=True)
     return
   except (OSError,ValueError,KeyError):pass
   print('Incomplete evidence; no writes',flush=True)
   return
  time.sleep(15)
 print('Evidence wait expired; no writes',flush=True)
if __name__=='__main__':main()
