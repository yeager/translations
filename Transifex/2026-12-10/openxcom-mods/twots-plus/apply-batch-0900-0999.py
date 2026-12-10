import json,re
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence';BASE='https://rest.api.transifex.com'
rows=json.load(open(D/'review-proposal-0900-0999.json'));batch=json.load(open(D/'batch-0900-0999.json'))
c={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);c[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+c['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
def all(path,params):
 u=BASE+'/'+path;out=[]
 while u:
  r=S.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
ss=all('resource_strings',{'filter[resource]':RID});tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});sm={x['id']:x for x in ss};tm={x['relationships']['resource_string']['data']['id']:x for x in tt}
assert len(sm)==1187 and len(tm)==1187 and len(rows)==100,(len(sm),len(rows),len(tm))
patch=[]
for e in batch:
 x=rows[e['i']-900];src=sm[x['string_id']]['attributes']['strings'].get('other','');tr=tm[x['string_id']];cur=(tr['attributes'].get('strings') or {}).get('other','')
 assert src==x['source'],'source drift '+x['key'];assert tr['id']==x['translation_id'],'id drift '+x['key']
 if cur:
  assert cur==e['t'],'target was filled concurrently; inspect '+x['key']
  continue
 assert sorted(re.findall(r'\{[^{}]+\}',src))==sorted(re.findall(r'\{[^{}]+\}',e['t'])),'placeholder mismatch '+x['key']
 patch.append({'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':e['t']}}})
for i in range(0,len(patch),80):
 r=S.patch(BASE+'/resource_translations',json={'data':patch[i:i+80]},timeout=60);r.raise_for_status();print('updated batch',i+1,'-',min(i+80,len(patch)),flush=True)
# Read the entire written range back by fresh API lookup.
tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in tt};read=[]
for e in batch:
 x=rows[e['i']-900];v=(tm[x['string_id']]['attributes'].get('strings') or {}).get('other','');assert v==e['t'],'readback mismatch '+x['key'];read.append({'appearance_order':e['i'],'string_id':x['string_id'],'translation_id':x['translation_id'],'key':x['key'],'source':x['source'],'target':{'other':v},'reviewed':tm[x['string_id']]['attributes'].get('reviewed'),'proofread':tm[x['string_id']]['attributes'].get('proofread')})
(D/'readback-0900-0999.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');print('exact readbacks',len(read))
