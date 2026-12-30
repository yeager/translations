#!/usr/bin/env python3
"""Check current public source and Swedish text for signed header warnings."""
import json,time
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description
ROOT=Path(__file__).resolve().parent
NAMES=('libpsl-dev','libssh2-1-dev','libxfixes-dev','libxi-dev')
def main():
 s=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
 folder=ROOT/'.ddtp-signed-qa'/s['release_sha256']
 inventory={}
 for f in folder.glob('DDTP-signed-qa-inventory-???.json'):
  for r in json.loads(f.read_text()):
   if r['package'] in NAMES:inventory[r['package']]=r
 out={}
 for name in NAMES:
  try:
   row=inventory[name]
   desc,published=verify_description(dict(row,description_id=None),delay=10,with_publication=True)
   if not published:print(name,'not public',flush=True);continue
   time.sleep(10);url,short,long=public_description(name,desc)
   if not short or not long:print(name,'no Swedish',flush=True);continue
   out[name]=dict(description_id=desc,url=url,short_trans=short,long_trans=long,observed_at=time.time())
   (ROOT/'DDTP-header-public-observations-178.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
   print(name,'observed',flush=True)
  except Exception as e:print(name,type(e).__name__,flush=True)
if __name__=='__main__':main()
