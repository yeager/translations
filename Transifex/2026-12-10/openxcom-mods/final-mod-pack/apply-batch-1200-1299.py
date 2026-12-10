import json,re
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:final-mod-pack';BASE='https://rest.api.transifex.com'
rows=json.loads((D/'review-proposal-1200-1299.json').read_text());batch=json.loads((D/'batch-1200-1299.json').read_text());config={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);config[k]=v.strip().strip('"\'')
s=requests.Session();s.headers.update({'Authorization':'Bearer '+config['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
def all(path,params):
 u=BASE+'/'+path;out=[]
 while u:
  r=s.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
ss=all('resource_strings',{'filter[resource]':RID});tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});sm={x['id']:x for x in ss};tm={x['relationships']['resource_string']['data']['id']:x for x in tt};assert len(sm)==1487 and len(tm)==1487
patch=[]
for e in batch:
 x=rows[e['i']-1200];src=sm[x['string_id']]['attributes']['strings'].get('other','');tr=tm[x['string_id']];cur=(tr['attributes'].get('strings') or {}).get('other','')
 assert src==x['source'] and tr['id']==x['translation_id'],x['key']
 if cur==e['t']:continue
 assert cur==(x.get('previous_target') or ''),'target changed concurrently: '+x['key']
 assert sorted(re.findall(r'\{[^{}]+\}',src))==sorted(re.findall(r'\{[^{}]+\}',e['t'])),'placeholder mismatch: '+x['key']
 patch.append({'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':e['t']}}})
for i in range(0,len(patch),80):
 r=s.patch(BASE+'/resource_translations',json={'data':patch[i:i+80]},timeout=60);r.raise_for_status();print('updated',i+1,'-',min(i+80,len(patch)),flush=True)
tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in tt};read=[]
for e in batch:
 x=rows[e['i']-1200];tr=tm[x['string_id']];v=(tr['attributes'].get('strings') or {}).get('other','');assert v==e['t'],x['key'];read.append({'appearance_order':x['i'],'string_id':x['string_id'],'translation_id':x['translation_id'],'key':x['key'],'source':x['source'],'target':{'other':v},'reviewed':tr['attributes'].get('reviewed'),'proofread':tr['attributes'].get('proofread')})
(D/'readback-1200-1299.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');print('exact readbacks',len(read))
