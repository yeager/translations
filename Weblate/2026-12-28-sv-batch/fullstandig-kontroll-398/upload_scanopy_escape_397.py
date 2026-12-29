import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
def req(m,url,**kw):
 while True:
  r=s.request(m,url,timeout=90,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
old=next(u for u in json.load(open('live-full-review-393/scanopy--scanopy.json')) if u['context']=='discovery_routedNetworksLarge')
new='Undernäten är stora och skanningen kan ta flera timmar: '+chr(10)+'{subnets}.'
u=req('GET',old['url'])
assert u['source']==old['source'] and not u['approved']
if u['target']!=[new]:
 assert u['target'] in [old['target'], ['Undernäten är stora och skanningen kan ta flera timmar: '+chr(92)+'n{subnets}.']]
 req('PATCH',old['url'],json={'target':[new],'state':20})
v=req('GET',old['url']);assert v['target']==[new]
Path('scanopy-escape-397-readback.json').write_text(json.dumps({'source':v['source'],'target':v['target'],'url':v['url'],'context':v['context']},ensure_ascii=False,indent=2))
print('Återläst',v['context'])
