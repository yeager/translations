import json,time,requests,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
old={e['context']:e for e in json.load(open('omniget-live-checks.json'))}
out=[]
for e in polib.pofile('omni-review-383.po'):
 r=s.get(old[e.msgctxt]['url'],timeout=60)
 if r.status_code==429:
  print('rate limited',r.headers.get('Retry-After'));break
 r.raise_for_status();j=r.json()
 out.append({'context':e.msgctxt,'source':j['source'],'current':j['target'],'old':old[e.msgctxt]['target'],'proposal':e.msgstr,'url':j['url'],'state':j['state']})
 time.sleep(2.5)
json.dump(out,open('omni-review-383-live.json','w'),ensure_ascii=False,indent=2)
for x in out:print(x['context'],repr(x['current'][0]),'=>',repr(x['proposal']))
