import json,requests
from pathlib import Path
E={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/'
def get(path,params=None):
 out=[];u=base+path
 while u:
  r=s.get(u,params=params,timeout=60);r.raise_for_status();d=r.json();out+=d.get('data',[]);u=(d.get('links')or{}).get('next');params=None
 return out
rid='o:ddennedy:p:shotcut:r:b2dd924aaa7b89974223d14970b7072d'
for endpoint,params,outname in [
 ('resource_strings',{'filter[resource]':rid},'source-strings.json'),
 ('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'},'swedish-translations.json')]:
 data=get(endpoint,params)
 Path('translations/Transifex/2026-12-15/shotcut/'+outname).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print(endpoint,len(data))
