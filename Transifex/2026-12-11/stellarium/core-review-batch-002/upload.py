import json,time,requests
from pathlib import Path
D=Path('/tmp/stellarium-core-work-20261211/batch-002'); env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if line.startswith('TRANSIFEX_TOKEN='):env['token']=line.split('=',1)[1].strip().strip('"\'')
H={'Authorization':'Bearer '+env['token'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com'
rows=json.loads((D/'candidates.json').read_text()); responses=[]
for i,x in enumerate(rows,1):
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for n in range(8):
  r=requests.patch(base+'/resource_translations/'+x['translation_id'],headers=H,json=body,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**n,20));continue
  r.raise_for_status();break
 else:raise RuntimeError('PATCH retry exhausted '+x['source'])
 a=r.json()['data']['attributes'];got=a.get('strings') or {}
 if got!={'other':x['target']} or a.get('reviewed') is not True:raise RuntimeError('PATCH response mismatch '+x['source'])
 responses.append({'translation_id':x['translation_id'],'target':x['target'],'reviewed':True,'status':r.status_code})
 if i%10==0:print(f'patched {i}/{len(rows)}',flush=True)
(D/'upload-response.json').write_text(json.dumps(responses,ensure_ascii=False,indent=2)+'\n')
read=[]
for i,x in enumerate(rows,1):
 for n in range(8):
  r=requests.get(base+'/resource_translations/'+x['translation_id'],headers=H,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**n,20));continue
  r.raise_for_status();break
 else:raise RuntimeError('GET retry exhausted '+x['source'])
 a=r.json()['data']['attributes'];current=a.get('strings') or {}
 exact=current=={'other':x['target']} and a.get('reviewed') is True
 read.append({'translation_id':x['translation_id'],'source':x['source'],'target':x['target'],'readback':current,'reviewed':a.get('reviewed'),'exact':exact})
 if not exact:raise RuntimeError('Independent readback mismatch '+x['source'])
 if i%10==0:print(f'readback {i}/{len(rows)}',flush=True)
(D/'api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploaded':len(responses),'readback_exact':sum(x['exact'] for x in read),'changed':sum(x['old_target']!=x['target'] for x in rows)},ensure_ascii=False))
