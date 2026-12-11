import json
from pathlib import Path
import requests
D=Path(__file__).parent; p=D/'live-rows.json'; rows=json.loads(p.read_text()); changes={}
for row in rows:
 after={k:v for k,v in row['target_forms'].items()}
 for k,v in after.items():
  while '  ' in v:v=v.replace('  ',' ')
  after[k]=v
 if after!=row['target_forms']:
  changes[row['translation_id']]={'before':row['target_forms'],'after':after,'row':row}
env=Path.home()/'.config/l10n/transifex.env'; token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations'
pending={}
for tid,c in changes.items():
 resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status(); attrs=resp.json()['data']['attributes']; curr=attrs.get('strings') or {}
 if curr==c['after']:
  c['row']['target_forms']=curr;c['status']='already-corrected';continue
 if attrs.get('reviewed'):
  c['row']['target_forms']=curr;c['status']='reviewed-protected';continue
 if curr!=c['before']: raise SystemExit('Concurrent content change: '+tid)
 pending[tid]=c
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"';groups={}
for tid,c in pending.items():groups.setdefault(tid.split(':s:',1)[0],[]).append({'id':tid,'type':'resource_translations','attributes':{'strings':c['after']}})
for resource,data in groups.items():
 r=s.patch(base,json={'data':data},timeout=120);r.raise_for_status()
s.headers.pop('Content-Type',None)
for tid,c in pending.items():
 r=s.get(base+'/'+tid,timeout=60);r.raise_for_status();actual=r.json()['data']['attributes'].get('strings') or {}
 if actual!=c['after']:raise SystemExit('Readback mismatch '+tid)
 c['row']['target_forms']=actual;c['status']='updated-readback-verified'
for tid,c in changes.items():c['row'].pop('translation_id',None)
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'spacing-correction-receipt.json').write_text(json.dumps([{k:v for k,v in c.items() if k!='row'}|{'translation_id':tid} for tid,c in changes.items()],ensure_ascii=False,indent=2)+'\n')
print('changed:',len(changes),'API updated:',len(pending),'statuses:',{st:sum(c['status']==st for c in changes.values()) for st in {c['status'] for c in changes.values()}})
