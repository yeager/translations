import json,time,requests,concurrent.futures
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
rids=['o:danielnylander:p:l10n-lint:r:l10n-lint-pot','o:danielnylander:p:l10n-lint:r:l10n-lint-gtk-pot','o:danielnylander:p:l10n-lint:r:l10n-lint-man']
def get(rid,kind):
 endpoint='resource_strings' if kind=='s' else 'resource_translations';u='https://rest.api.transifex.com/'+endpoint;params={'filter[resource]':rid}
 if kind=='t':params['filter[language]']='l:sv'
 out=[]
 while u:
  for attempt in range(10):
   x=requests.get(u,headers=H,params=params if u.endswith(endpoint) else None,timeout=60)
   if x.status_code==429:time.sleep(int(x.headers.get('Retry-After','5'))+attempt);continue
   x.raise_for_status();break
  d=x.json();out+=d['data'];u=d.get('links',{}).get('next');params=None
 return out
allrows=[]
for rid in rids:
 ss=get(rid,'s');tt=get(rid,'t');tm={x['relationships']['resource_string']['data']['id']:x for x in tt}
 for s in ss:
  t=tm.get(s['id']);a=s['attributes'];ta=(t['attributes'] if t else {}) or {};strings=ta.get('strings') or {}
  allrows.append({'resource':rid,'resource_string_id':s['id'],'id':t['id'] if t else None,'source':a.get('strings',{}).get('other') or a.get('key',''),'context':a.get('context'),'translation':strings.get('other'),'reviewed':ta.get('reviewed')})
(D/'current.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
print('rows',len(allrows),'empty',sum(not r['translation'] for r in allrows),'reviewed',sum(r['reviewed'] is True for r in allrows))
for r in allrows:print(r['resource'].rsplit(':',1)[-1],r['id'],repr(r['source']),'=>',repr(r['translation']),repr(r['context']))
