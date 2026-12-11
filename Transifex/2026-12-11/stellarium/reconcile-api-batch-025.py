import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
items=json.loads((ROOT/'planetary-features-api-review-batch-025.json').read_text(encoding='utf-8'))
corrections={
'Tongan (Polynesia) goddess invoked for favorable seasons for the crops.':'Tongansk gudinna (Polynesien) som man åkallar för att grödorna ska få goda växtsäsonger.',
'Polish god of the fields, of the tilling.':'Polsk gud över åkrarna och jordbearbetningen.'}
t=next(z.split('=',1)[1].strip().strip('"\'') for z in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if z.startswith('TRANSIFEX_TOKEN='));base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};s=requests.Session()
def get(tid):
 for n in range(7):
  q=s.get(base+'/resource_translations/'+tid,headers=headers,timeout=60)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();return q.json()['data']['attributes']
 raise RuntimeError('read retry exhausted')
for x in items:
 a=get(x['translation_id']); current=a.get('strings',{}).get('other')
 if a.get('reviewed') is not True:raise RuntimeError('Expected reviewed row: '+x['source'])
 x['pre_reconciliation_target']=x['target'];x['previous_target']=current;x['target']=corrections.get(x['source'],current);x['reviewed']=True;x['browser_verified']=False;x['api_verified']=True
print('API readback:',len(items),'reviewed rows; correcting',sum(x['previous_target']!=x['target'] for x in items),'translations')
for x in items:
 if x['previous_target']==x['target']:continue
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for n in range(7):
  q=s.patch(base+'/resource_translations/'+x['translation_id'],headers={**headers,'Content-Type':'application/vnd.api+json'},json=body,timeout=60)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();break
 else:raise RuntimeError('PATCH retry exhausted: '+x['source'])
readback=[]
for x in items:
 a=get(x['translation_id']);actual=a.get('strings',{}).get('other')
 if actual!=x['target'] or a.get('reviewed') is not True:raise RuntimeError('readback mismatch: '+x['source'])
 readback.append({'translation_id':x['translation_id'],'source':x['source'],'target':actual,'reviewed':True})
(ROOT/'planetary-features-api-review-batch-025.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(ROOT/'planetary-features-api-review-batch-025-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback confirmed:',len(readback),'reviewed rows')
