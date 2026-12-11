import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.loads((ROOT/'planetary-features-api-review-batch-029.json').read_text(encoding='utf-8'))
t=next(z.split('=',1)[1].strip().strip('"\'') for z in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if z.startswith('TRANSIFEX_TOKEN='));base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};s=requests.Session()
def req(method,url,**kw):
 hdr=kw.pop('headers',headers)
 for n in range(8):
  q=s.request(method,url,headers=hdr,timeout=60,**kw)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();return q
 raise RuntimeError('retry exhausted: '+url)
for x in rows:
 a=req('GET',base+'/resource_translations/'+x['translation_id']).json()['data']['attributes']
 if a.get('reviewed') is not False or a.get('strings',{}).get('other')!=x['original_target']:raise RuntimeError('preflight conflict: '+x['source'])
print('API preflight:',len(rows),'unchanged unreviewed lines; corrections:',sum(x['target']!=x['original_target'] for x in rows))
for x in rows:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 req('PATCH',base+'/resource_translations/'+x['translation_id'],headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'},json=body)
readback=[]
for x in rows:
 a=req('GET',base+'/resource_translations/'+x['translation_id']).json()['data']['attributes'];v=a.get('strings',{}).get('other')
 if v!=x['target'] or a.get('reviewed') is not True:raise RuntimeError('readback mismatch: '+x['source'])
 readback.append({'translation_id':x['translation_id'],'source':x['source'],'target':v,'reviewed':True})
(ROOT/'planetary-features-api-review-batch-029-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback verified:',len(readback),'reviewed rows')
