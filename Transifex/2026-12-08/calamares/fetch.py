import json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
base='https://rest.api.transifex.com/'
def get(path,params):
 out=[];url=base+path
 while url:
  r=requests.get(url,headers=h,params=params,timeout=60);r.raise_for_status();d=r.json();out.extend(d['data']);url=d.get('links',{}).get('next');params=None
 return out
resources=['o:calamares:p:calamares:r:calamares','o:calamares:p:calamares:r:dummypythonqt','o:calamares:p:calamares:r:fdo','o:calamares:p:calamares:r:python']
rows=[]
for rid in resources:
 ss=get('resource_strings',{'filter[resource]':rid});ts=get('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
 tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 for s in ss:
  t=tm.get(s['id']);
  if not t: continue
  a=s['attributes'];ta=t['attributes'];rows.append({'resource':rid,'resource_string_id':s['id'],'id':t['id'],'source':a.get('strings',{}).get('other') or a.get('key',''),'context':a.get('context'),'translation':ta.get('strings',{}).get('other'),'reviewed':ta.get('reviewed'),'occurrences':a.get('occurrences')})
(D/'before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('rows',len(rows),'untranslated',sum(not r['translation'] for r in rows),'reviewed',sum(r['reviewed'] is True for r in rows))
