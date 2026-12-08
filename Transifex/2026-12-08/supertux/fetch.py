import json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
def get(endpoint,params):
 out=[];url='https://rest.api.transifex.com/'+endpoint
 while url:
  r=requests.get(url,headers=h,params=params,timeout=(8,30));r.raise_for_status();d=r.json();out.extend(d['data']);url=d.get('links',{}).get('next');params=None
 return out
rows=[]
for rid in json.load(open(D/'resources.json')):
 ss=get('resource_strings',{'filter[resource]':rid});ts=get('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 for s in ss:
  t=tm.get(s['id'])
  if not t:continue
  a=s['attributes'];ta=t['attributes'];rows.append({'id':t['id'],'resource':rid.split(':r:')[-1],'source':a.get('strings',{}).get('other') or a.get('key',''),'context':a.get('context'),'translation':ta.get('strings',{}).get('other'),'reviewed':ta.get('reviewed'),'occurrences':a.get('occurrences')})
 print(rid,len(ss),'strings',sum(x['resource']==rid.split(':r:')[-1] for x in rows),flush=True)
(D/'before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('TOTAL',len(rows))
