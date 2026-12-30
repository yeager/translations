#!/usr/bin/env python3
"""Read current DDTSS revisions for source-language warnings."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc
ROOT=Path(__file__).resolve().parent
NAMES=('ruby-bcrypt-pbkdf','python3-async-timeout','libreoffice-l10n-en-gb',
 'libfinance-quote-perl','libapache2-mod-wsgi-py3','libbsd-dev','libcrypt-urandom-perl',
 'liblingua-preferred-perl','libtext-markdown-perl','libmath-random-isaac-xs-perl',
 'libarray-utils-perl','libclass-load-xs-perl','libmoose-perl','libcyrus-imap-perl',
 'liblocale-currency-format-perl','libelementary-data')
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv');out={}
 for name in NAMES:
  try:
   p=c.get_review_page(name)
   out[name]=dict(p,observed_at=time.time())
   print(name,p['owner'],flush=True)
   (ROOT/'DDTP-flagged-live-observations-172.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
  except Exception as e:print(name,type(e).__name__,flush=True)
  time.sleep(10)
if __name__=='__main__':main()
