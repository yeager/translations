import json
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:commendations-mod';BASE='https://rest.api.transifex.com'
rows=json.load(open(D/'review-proposal.json'));initial={x['string_id']:x for x in json.load(open(D/'readback.json'))};changes=json.load(open(D/'qa-followups.json'))
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+conf['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
def get_all(path,params):
 url=BASE+'/'+path;out=[]
 while url:
  r=S.get(url,params=params,timeout=90);r.raise_for_status();j=r.json();out+=j['data'];url=j.get('links',{}).get('next');params=None
 return out
ts=get_all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['id']:x for x in ts}
patch=[]
for c in changes:
 x=next(x for x in rows if x['key']==c['key']);a=tm[x['translation_id']]['attributes'];cur=(a.get('strings') or {}).get('other','')
 assert cur==initial[x['string_id']]['readback_after_flag_attempt'], 'out-of-band edit; stop '+x['key']
 patch.append({'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':c['new_target']}}})
if patch:
 r=S.patch(BASE+'/resource_translations',json={'data':patch},timeout=120);r.raise_for_status()
 readback=get_all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['id']:x for x in readback}
 for c in changes:
  x=next(x for x in rows if x['key']==c['key']);cur=tm[x['translation_id']]['attributes']['strings']['other'];assert cur==c['new_target'], 'readback mismatch '+x['key']
 old=json.load(open(D/'readback.json'));idx={x['string_id']:x for x in old}
 for x in rows:idx[x['string_id']]['target']=x['target'];idx[x['string_id']]['readback']=tm[x['translation_id']]['attributes']['strings']['other'];idx[x['string_id']]['readback_after_flag_attempt']=idx[x['string_id']]['readback']
 (D/'readback.json').write_text(json.dumps(list(idx.values()),ensure_ascii=False,indent=2)+'\n')
print('API followups saved/read back',len(changes))
