import json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
rids=['o:linuxdeepin:p:deepin-boot-maker:r:deepin-boot-maker-v2-ts','o:linuxdeepin:p:deepin-boot-maker:r:deepin-boot-maker-desktop-ts','o:linuxdeepin:p:deepin-boot-maker:r:34166b204fcb7d08c4ab6b76d212002c','o:linuxdeepin:p:deepin-boot-maker:r:3ad823c17b908ee2e11867d21b6583cb']
def get(endpoint,params):
 out=[];url='https://rest.api.transifex.com/'+endpoint
 while url:
  r=requests.get(url,headers=h,params=params,timeout=60);r.raise_for_status();d=r.json();out.extend(d['data']);url=d.get('links',{}).get('next');params=None
 return out
rows=[]
for rid in rids:
 ss=get('resource_strings',{'filter[resource]':rid});ts=get('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 for s in ss:
  t=tm.get(s['id'])
  if not t:continue
  a=s['attributes'];ta=t['attributes'];rows.append({'id':t['id'],'resource':rid,'source':a.get('strings',{}).get('other') or a.get('key',''),'context':a.get('context'),'translation':(ta.get('strings') or {}).get('other'),'reviewed':ta.get('reviewed'),'occurrences':a.get('occurrences')})
(D/'before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
r=requests.get('https://rest.api.transifex.com/projects/o:linuxdeepin:p:deepin-boot-maker',headers=h,timeout=60);r.raise_for_status();d=r.json()['data'];a=d['attributes'];(D/'project-status.json').write_text(json.dumps({'id':d['id'],'archived':a.get('archived'),'modified':a.get('datetime_modified'),'repository_url':a.get('repository_url')},ensure_ascii=False,indent=2)+'\n')
for i,x in enumerate(rows,1):print(f"{i:03d} [{x['reviewed']}] {x['source']!r} => {x['translation']!r} | {x['resource']} | {x['context']!r}")
print('COUNT',len(rows),'empty',sum(not x['translation'] for x in rows),'archived',a.get('archived'))
