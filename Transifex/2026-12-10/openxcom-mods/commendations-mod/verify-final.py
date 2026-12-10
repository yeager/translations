import json
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:commendations-mod';BASE='https://rest.api.transifex.com'
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+conf['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def all(path,params):
 u=BASE+'/'+path;out=[]
 while u:
  r=S.get(u,params=params,timeout=90);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
sources=all('resource_strings',{'filter[resource]':RID});trs=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'})
proposal=json.load(open(D/'review-proposal.json'));sm={x['id']:x for x in sources};tm={x['relationships']['resource_string']['data']['id']:x for x in trs};out=[]
assert len(proposal)==len(sm)==len(tm)==183
for x in proposal:
 src=sm[x['string_id']]['attributes']['strings'].get('other','');tr=tm[x['string_id']];dst=(tr['attributes'].get('strings') or {}).get('other','')
 assert src==x['source'].get('other',''),'source drift '+x['key'];assert dst==x['target']['other'],'final API mismatch '+x['key']
 out.append({'string_id':x['string_id'],'translation_id':tr['id'],'key':x['key'],'source':src,'target':dst,'reviewed':tr['attributes'].get('reviewed'),'proofread':tr['attributes'].get('proofread')})
(D/'final-live-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('current sources/translations matched proposal:',len(out),'reviewed flags true:',sum(x['reviewed'] is True for x in out))
