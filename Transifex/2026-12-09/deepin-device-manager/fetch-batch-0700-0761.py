import json
from pathlib import Path
import requests
root=Path(__file__).parent
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
h={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'}
base='https://rest.api.transifex.com'
resources=['o:linuxdeepin:p:deepin-device-manager:r:deepin-device-manager','o:linuxdeepin:p:deepin-device-manager:r:b97583e592a1a4cda05b276b6f193e45']
rows=[]
for res in resources:
 url=base+'/resource_translations'; params={'filter[resource]':res,'filter[language]':'l:sv','include':'resource_string'}
 while url:
  r=requests.get(url,headers=h,params=params,timeout=60); r.raise_for_status(); d=r.json(); inc={z['id']:z['attributes'] for z in d.get('included',[]) if z['type']=='resource_strings'}
  for item in d['data']:
   i=item.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id'); src=inc.get(i,{}).get('strings',{}).get('other')
   rows.append({'id':item['id'],'resource':res,'source':src,'target':(item.get('attributes',{}).get('strings') or {}).get('other'),'reviewed':item.get('attributes',{}).get('reviewed',False)})
  url=d.get('links',{}).get('next'); params=None
local=json.loads((root/'live.json').read_text()); idx={x['id']:x for x in local}
for x in rows:
 if x['id'] in idx:
  x['order']=idx[x['id']]['order'];x['context']=idx[x['id']].get('context','')
(root/'live-batch-0700-0761.json').write_text(json.dumps([x for x in rows if x.get('resource')==resources[0] and 700<=x.get('order',-1)<762],ensure_ascii=False,indent=2)+'\n')
(root/'live-api-main-and-legacy-batch-0700-0761.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('fetched rows',len(rows),'main batch',sum(x.get('resource')==resources[0] and 700<=x.get('order',-1)<762 for x in rows))
for x in rows:
 if x.get('resource')==resources[0] and 700<=x.get('order',-1)<762: print(x['order'],repr(x['source']),repr(x['target']),repr(x.get('context')))
