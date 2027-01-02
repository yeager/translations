#!/usr/bin/env python3
"""Verify public description ID bytes against the signed package Description-md5."""
import hashlib,html,re,time,urllib.request

def matching_signed_description(package, short, long, expected_md5):
 """Bound historical lookups and require the signed description hash."""
 from urllib.parse import urlencode
 from ddtp_queue_review_corrected import canon
 def fetch(url):
  with urllib.request.urlopen(url,timeout=25) as r:
   return r.read().decode('utf-8','replace')
 listing=fetch('https://ddtp.debian.org/ddt.cgi?'+urlencode({'package':package}))
 ids=sorted(set(map(int,re.findall(r'ddt\.cgi\?desc_id=(\d+)',listing))),reverse=True)[:5]
 for desc in ids:
  time.sleep(3)
  body=fetch(f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}')
  if 'This Description was in forky' not in body and 'This Description is in forky' not in body:continue
  m=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
  if not m:continue
  clean=lambda x:html.unescape(re.sub(r'<[^>]+>','',x))
  s,l=clean(m.group(1)),clean(m.group(2))
  md5=hashlib.md5((s+'\n'+l+'\n').encode()).hexdigest()
  if md5==expected_md5 and canon(s)==canon(short) and canon(l)==canon(long):
   return desc,md5
 raise ValueError('No matching signed Forky description in bounded lookup')

def public_description_md5(desc):
 if type(desc) is not int or desc<=0:raise ValueError('Invalid description ID')
 with urllib.request.urlopen(f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}',timeout=30) as r:
  body=r.read().decode('utf-8','replace')
 m=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
 if not m:raise ValueError('Missing public description')
 clean=lambda x:html.unescape(re.sub(r'<[^>]+>','',x))
 return hashlib.md5((clean(m.group(1))+'\n'+clean(m.group(2))+'\n').encode()).hexdigest()

if __name__=='__main__':
 import json,sys
 for f in sys.argv[1:]:
  for r in json.load(open(f)):
   time.sleep(4)
   try: print(r['package'],r['description_md5']==public_description_md5(r['description_id']),flush=True)
   except Exception as e:print(r['package'],str(e),flush=True)
