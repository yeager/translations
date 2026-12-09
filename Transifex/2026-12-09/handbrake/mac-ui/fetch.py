import json,urllib.request
from pathlib import Path
b=Path(__file__).parent; p='o:HandBrakeProject:p:mac-ui';res=p+':r:enxliff';tok=next(l.split('=',1)[1] for l in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if l.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json'}
def get_all(url):
 out=[]
 while url:
  with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as r:d=json.load(r)
  out.extend(d.get('data',[]));url=d.get('links',{}).get('next')
 return out
ss=get_all(f'https://rest.api.transifex.com/resource_strings?filter[resource]={res}');tt=get_all(f'https://rest.api.transifex.com/resource_translations?filter[resource]={res}&filter[language]=l:sv_SE');rr=get_all(f'https://rest.api.transifex.com/resources?filter[project]={p}')
for n,x in [('source.json',ss),('translations.json',tt),('resources.json',rr)]: (b/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
print('resources',[(x['id'],x['attributes']['string_count']) for x in rr],'source',len(ss),'sv',len(tt))
