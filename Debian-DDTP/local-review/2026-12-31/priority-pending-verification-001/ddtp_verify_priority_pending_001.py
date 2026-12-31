#!/usr/bin/env python3
"""Read public descriptions once per revision, with paced requests."""
import html,json,re,time,urllib.request
from pathlib import Path
from ddtp_queue_review_corrected import canon
ROOT=Path(__file__).resolve().parent
def main():
 rows=json.loads((ROOT/'DDTP-priority-pending-comparison-001.json').read_text())
 result=[]
 for i,r in enumerate(rows):
  if i:time.sleep(10)
  url='https://ddtp.debian.org/ddt.cgi?desc_id='+str(int(r['description_id']))+'&language=sv'
  status='unverified'
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'ddtp-sv-verifier/1.0'})
   with urllib.request.urlopen(req,timeout=30) as response:body=response.read().decode('utf-8','replace')
   en=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
   sv=re.search(r'<pre>\s*Description-sv: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
   clean=lambda s:canon(html.unescape(re.sub(r'<[^>]+>','',s)))
   if not en or (clean(en[1]),clean(en[2]))!=(canon(r['original_short']),canon(r['original_long'])):
    status='source_unverified_or_changed'
   elif not sv:status='no_public_swedish'
   else:
    actual=(clean(sv[1]),clean(sv[2]))
    expected=(canon(r['candidate_short']),canon(r['candidate_long']))
    p=r['proposed_change']
    proposed=(canon(r['candidate_short']),canon(p.get('candidate_long',r['candidate_long'])))
    status='public_matches_saved' if actual==expected else 'public_matches_proposal' if actual==proposed else 'public_other_text'
  except Exception as exc:status='read_error:'+type(exc).__name__
  result.append(dict(package=r['package'],description_id=r['description_id'],source_sha256=r['source_sha256'],
                     status=status,url=url,checked_at=time.time()))
  print(r['package'],status,flush=True)
  (ROOT/'DDTP-priority-pending-public-check-001.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
