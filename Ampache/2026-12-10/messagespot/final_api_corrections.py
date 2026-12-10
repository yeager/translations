import json,re
from pathlib import Path
import requests
D=Path(__file__).parent;p=Path.home()/'.config/l10n/transifex.env';env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations';H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text()); edits={1512:'Fel: app-nyckel, app-hemlighet och Dropbox-kod krävs för Dropbox-kataloger',1989:'Hittades via ”%1$s”: %2$s från %3$s, %4$s'};done=[]
for order,target in edits.items():
 u=next(x for x in rows if x['appearance_order']==order);source=u['source'];tokens=lambda s:sorted(re.findall(r'%(?:\d+\$)?[sd]|%%',s))
 if tokens(source.get('other',''))!=tokens(target):raise ValueError(f'placeholder mismatch at {order}')
 before=u.get('translation') or {};rid=u['id'];q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes'];live=attrs.get('strings') or {}
 if live.get('other') not in (before.get('other'),target):raise RuntimeError(f'live changed at {order}: {live!r}')
 if live.get('other')!=target:
  q=requests.patch(base+'/'+rid,headers=H,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':{'other':target}}}},timeout=60)
  if q.status_code not in (200,201,204,409):q.raise_for_status()
  q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {}).get('other')!=target:raise RuntimeError(f'readback mismatch at {order}')
 u['translation']={'other':target};done.append({'id':rid,'order':order,'before':before,'after':target,'placeholder_check':True,'api_readback':True})
 for f in D.glob('review-new-*.json'):
  obj=json.loads(f.read_text());changed=False
  for rec in obj.get('rows',[]):
   if rec.get('id')==rid:
    rec['target_after']=target;rec['api_readback']=True;rec['reason']='Termbankens app-nyckel/app-hemlighet-form och naturlig svensk sökträffstext; platshållarna bevaras.';changed=True
  if changed:f.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'final-api-corrections.json').write_text(json.dumps(done,ensure_ascii=False,indent=2)+'\n')
print('corrected',len(done),'placeholder checks passed; API readbacks',sum(x['api_readback'] for x in done))
