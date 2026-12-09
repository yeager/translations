import json,time,urllib.request
from pathlib import Path
b=Path(__file__).parent
p='o:Jeux:p:democracy-3'
tok=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json'}
def get_all(url):
 out=[]
 while url:
  for n in range(7):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=60) as r:d=json.load(r)
    break
   except Exception:
    if n==6:raise
    time.sleep(min(2**n,20))
  out.extend(d.get('data',[]));url=d.get('links',{}).get('next')
 return out
resources=get_all(f'https://rest.api.transifex.com/resources?filter[project]={p}')
(b/'resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2)+'\n')
for j,res in enumerate(resources):
 rid=res['id']; s=get_all(f'https://rest.api.transifex.com/resource_strings?filter[resource]={rid}');t=get_all(f'https://rest.api.transifex.com/resource_translations?filter[resource]={rid}&filter[language]=l:sv')
 key=res['attributes']['slug'];(b/f'{key}-source.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n');(b/f'{key}-sv.json').write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
 empty=sum(not any((x['attributes'].get('strings') or {}).values()) for x in t)
 print(j+1,res['attributes']['name'],'source',len(s),'sv',len(t),'empty',empty,flush=True)
