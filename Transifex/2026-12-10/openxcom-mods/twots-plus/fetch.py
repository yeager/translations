import json
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence'
c={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);c[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+c['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'});B='https://rest.api.transifex.com'
def all(path,params):
 u=B+'/'+path;out=[];page=0
 while u:
  r=S.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None;page+=1;print(path,'page',page,'items',len(out),flush=True)
 return out
res=next(x for x in all('resources',{'filter[project]':'o:openxcom:p:openxcom-mods'}) if x['id']==RID)
ss=all('resource_strings',{'filter[resource]':RID});tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in tt}
rows=[]
for src in sorted(ss,key=lambda x:x['attributes'].get('appearance_order',0)):
 a=src['attributes'];tr=tm.get(src['id']);t=(tr or {}).get('attributes',{})
 rows.append({'string_id':src['id'],'translation_id':(tr or {}).get('id'),'appearance_order':a.get('appearance_order'),'key':a.get('key'),'context':a.get('context') or '', 'developer_comment':a.get('developer_comment'),'occurrences':a.get('occurrences'),'source':a.get('strings'),'target':t.get('strings'),'reviewed':t.get('reviewed',False),'proofread':t.get('proofread',False)})
(D/'resource.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
with (D/'inventory.txt').open('w',encoding='utf-8') as f:
 for x in rows:f.write(json.dumps({k:x.get(k) for k in ['appearance_order','key','context','developer_comment','source','target']},ensure_ascii=False)+'\n')
print('resource',RID,'strings',len(rows),'targets',sum(bool(x['target'] and any(x['target'].values())) for x in rows),'empty',sum(not x['target'] or not any(x['target'].values()) for x in rows),'reviewed',sum(x['reviewed'] for x in rows),flush=True)
