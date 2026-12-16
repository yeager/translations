import json,requests
from pathlib import Path
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
root=Path(__file__).parent
p=root/'0ad-review-batch.json'; rows=json.loads(p.read_text())
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=['GET','PATCH'])))
base='https://rest.api.transifex.com/resource_translations/'
changes=[]
for row in rows:
 uid=row['id']; r=s.get(base+uid,timeout=45);r.raise_for_status(); live=r.json()['data']['attributes']
 original=row['target']['other']; now=live['strings'].get('other','')
 if now!=original and now!=row['reviewed_target']:
  raise RuntimeError(f'Live target changed after review; refusing overwrite {uid}')
 if now!=row['reviewed_target'] or not live.get('reviewed'):
  payload={'data':{'id':uid,'type':'resource_translations','attributes':{'strings':{'other':row['reviewed_target']},'reviewed':True}}}
  q=s.patch(base+uid,json=payload,timeout=45)
  if q.status_code not in (200,202):raise RuntimeError(f'PATCH failed {uid}: {q.status_code} {q.text[:500]}')
  changes.append({'id':uid,'status':q.status_code,'changed':now!=row['reviewed_target']})
read=[]
for row in rows:
 r=s.get(base+row['id'],timeout=45);r.raise_for_status();a=r.json()['data']['attributes']
 read.append({'id':row['id'],'target':a['strings'].get('other',''),'reviewed':a.get('reviewed')})
if not all(x['reviewed'] and x['target']==next(y['reviewed_target'] for y in rows if y['id']==x['id']) for x in read):raise RuntimeError('Readback mismatch')
(root/'0ad-api-actions.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(root/'0ad-live-readback.json').write_text(json.dumps({'count':len(read),'records':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(read),'api_updates':len(changes),'corrected':sum(x['changed'] for x in changes),'readback_verified':True}))
