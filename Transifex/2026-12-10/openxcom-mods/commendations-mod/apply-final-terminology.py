import json
from pathlib import Path
import requests
D=Path(__file__).parent;BASE='https://rest.api.transifex.com';RID='o:openxcom:p:openxcom-mods:r:commendations-mod';changes=json.load(open(D/'terminology-followups.json'))
if not changes: print('no edits');raise SystemExit
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+conf['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
def all(path,params):
 u=BASE+'/'+path;out=[]
 while u:
  r=S.get(u,params=params,timeout=90);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
tr=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['id']:x for x in tr}
for c in changes:
 a=tm[c['translation_id']]['attributes'];cur=(a.get('strings') or {}).get('other','');assert cur==c['old_target'],'live drift '+c['key']
payload={'data':[{'id':c['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':c['new_target']}}} for c in changes]}
r=S.patch(BASE+'/resource_translations',json=payload,timeout=120);r.raise_for_status()
tr=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['id']:x for x in tr};reads=[]
for c in changes:
 val=tm[c['translation_id']]['attributes']['strings']['other'];assert val==c['new_target'],'readback mismatch '+c['key'];reads.append((c['translation_id'],val))
readback=json.load(open(D/'readback.json'));idx={x['translation_id']:x for x in readback}
for c in changes:
 x=idx[c['translation_id']];x['target']={'other':c['new_target']};x['readback']=c['new_target'];x['readback_after_flag_attempt']=c['new_target']
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
print('saved and read back',len(reads))
