#!/usr/bin/env python3
"""Read public translations for flagged entries absent from the review form."""
import json,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description
ROOT=Path(__file__).resolve().parent
NAMES=('ruby-bcrypt-pbkdf','libfinance-quote-perl','libapache2-mod-wsgi-py3','libbsd-dev')
def main():
 records,rows=current_submitted_index(ROOT);out={}
 for n in NAMES:
  try:
   row=rows[n];desc,published=verify_description(dict(row,description_id=records[n]['description_id']),delay=10,with_publication=True)
   if not published:print(n,'not public',flush=True);continue
   time.sleep(10);url,short,long=public_description(n,desc)
   if not short or not long:print(n,'no Swedish',flush=True);continue
   out[n]=dict(description_id=desc,url=url,short_trans=short,long_trans=long,observed_at=time.time())
   (ROOT/'DDTP-public-flagged-observations-176.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
   print(n,'observed',flush=True)
  except Exception as e:print(n,type(e).__name__,flush=True)
if __name__=='__main__':main()
