import json
from pathlib import Path
import requests
D=Path(__file__).parent; p=D/'live-rows.json'; rows=json.loads(p.read_text())
r=next(x for x in rows if x['translation_id']=='o:django:p:django:r:contrib-gis:s:1de55e330c6ca5812fda3c536cb39a1f:l:sv')
before={'other':'Slugen %r är inte registrerad.'}; after={'other':'URL-segmentet %r är inte registrerat.'}
if r['target_forms']!=before:raise SystemExit('Local baseline changed')
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations';tid=r['translation_id']
resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status();attrs=resp.json()['data']['attributes']
if attrs.get('reviewed'):raise SystemExit('Reviewer-protected string')
if (attrs.get('strings') or {})!=before:raise SystemExit('API baseline changed')
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
resp=s.patch(base,json={'data':[{'id':tid,'type':'resource_translations','attributes':{'strings':after}}]},timeout=120);resp.raise_for_status();s.headers.pop('Content-Type',None)
resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status();actual=resp.json()['data']['attributes'].get('strings') or {}
if actual!=after:raise SystemExit('Readback mismatch')
r['target_forms']=actual
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'specific-term-receipt.json').write_text(json.dumps({'project':'o:django:p:django','language':'l:sv','translation_id':tid,'source':r['source_forms'],'before':before,'after':actual,'source_context':'django/contrib/gis/views.py splits the URL at the first slash and looks up that path segment in feed_dict.','source_reference':'https://github.com/django/django/blob/main/django/contrib/gis/views.py','readback_verified':True},ensure_ascii=False,indent=2)+'\n')
print('API readback verified')
