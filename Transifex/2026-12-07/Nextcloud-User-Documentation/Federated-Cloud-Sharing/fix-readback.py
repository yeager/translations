import json
from pathlib import Path
import requests
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-files-federated-cloud-sharing-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
rows=json.loads((b/'reviewed-rows.json').read_text());x=next(x for x in rows if x['source'].startswith('Go to your ``Files`` page'))
r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}}]},timeout=60);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};all=[]
while url:
 q=s.get(url,params=params,timeout=60);q.raise_for_status();j=q.json();all+=j['data'];url=j.get('links',{}).get('next');params=None
actual={a['id']:a['attributes'] for a in all}
for file in ['after.json','reviewed-rows.json','review-receipt.json']:
 p=b/file;d=json.loads(p.read_text());rs=d if isinstance(d,list) else d['rows']
 for z in rs:
  z['target']=x['target'] if z['id']==x['id'] else z['target'];z['target_other']=z['target']
  if z['id']==x['id']: z['readback_verified']=(actual[z['id']].get('strings')or{}).get('other')==x['target']
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Update PO target with polib.
import polib
p=b/'federated-cloud-sharing.sv.po';po=polib.pofile(str(p));entry=next(e for e in po if e.msgid==x['source']);entry.msgstr=x['target'];po.save(str(p))
(b/'targets.txt').write_text('\n'.join(z['target'] for z in rows)+'\n')
assert actual[x['id']]['strings']['other']==x['target'];print('fix saved and read back')
