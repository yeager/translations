import json
from pathlib import Path
import requests
root=Path(__file__).parent
ids=set(json.loads((root/'legacy-next-100-ids.json').read_text())); local=json.loads((root/'live.json').read_text()); idx={x['id']:x for x in local}
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};h={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'}
res='o:linuxdeepin:p:deepin-device-manager:r:b97583e592a1a4cda05b276b6f193e45';rows=[];url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':res,'filter[language]':'l:sv','include':'resource_string'}
while url:
 r=requests.get(url,headers=h,params=params,timeout=60);r.raise_for_status();d=r.json();inc={x['id']:x['attributes'] for x in d.get('included',[]) if x['type']=='resource_strings'}
 for x in d['data']:
  if x['id'] not in ids:continue
  sid=x.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=inc.get(sid,{});base=idx[x['id']];rows.append({'id':x['id'],'resource':res,'order':base['order'],'source':a.get('strings',{}).get('other'),'context':base.get('context',''),'target':(x.get('attributes',{}).get('strings') or {}).get('other'),'reviewed':x.get('attributes',{}).get('reviewed',False)})
 url=d.get('links',{}).get('next');params=None
rows.sort(key=lambda x:x['order']);assert len(rows)==100,len(rows)
(root/'live-batch-legacy-0013-0112.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('API rows',len(rows))
for x in rows:print(x['order'],repr(x['source']),repr(x['target']))
