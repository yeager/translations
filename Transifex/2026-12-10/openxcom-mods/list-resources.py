import json
from pathlib import Path
import requests
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+conf['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
B='https://rest.api.transifex.com'
def all(path,params):
 u=B+'/'+path;out=[]
 while u:
  r=S.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
resources=all('resources',{'filter[project]':'o:openxcom:p:openxcom-mods'})
out=[]
for res in resources:
 a=res['attributes'];out.append({'resource_id':res['id'],'name':a.get('name'),'slug':a.get('slug'),'string_count':a.get('string_count'),'word_count':a.get('word_count')})
Path(__file__).with_name('resource-inventory.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
out.sort(key=lambda x:x.get('string_count') or 10**9)
for x in out:print(f"{x['string_count']} strings / {x['word_count']} words — {x['name']}: {x['resource_id']}",flush=True)
print('resource total',len(out),flush=True)
