import json,requests
from pathlib import Path
D=Path(__file__).parent
rid='o:openxcom:p:openxcom-mods:r:brutal-ai'
cfg={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);cfg[k]=v.strip().strip('"\'')
s=requests.Session();s.headers.update({'Authorization':'Bearer '+cfg['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def getall(path,params):
 u='https://rest.api.transifex.com/'+path;out=[]
 while u:
  r=s.get(u,params=params,timeout=90);r.raise_for_status();j=r.json();out.extend(j['data']);u=j.get('links',{}).get('next');params=None
 return out
resources=getall('resources',{'filter[project]':'o:openxcom:p:openxcom-mods'})
resource=next(x for x in resources if x['id']==rid)
strings=getall('resource_strings',{'filter[resource]':rid})
translations=getall('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
tm={x['relationships']['resource_string']['data']['id']:x for x in translations}
rows=[]
for src in sorted(strings,key=lambda x:x['attributes'].get('appearance_order',0)):
 a=src['attributes'];tr=tm.get(src['id']);ta=tr.get('attributes',{}) if tr else {}
 rows.append({'string_id':src['id'],'translation_id':tr['id'] if tr else None,'appearance_order':a.get('appearance_order'),'key':a.get('key'),'context':a.get('context') or '', 'developer_comment':a.get('developer_comment'),'occurrences':a.get('occurrences'),'source':a.get('strings'),'target':ta.get('strings'),'reviewed':ta.get('reviewed',False),'proofread':ta.get('proofread',False)})
(D/'resource.json').write_text(json.dumps(resource,ensure_ascii=False,indent=2)+'\n')
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('resource',resource['id'],resource['attributes']['name'],'strings',len(strings),'targets',sum(bool(r['target']) for r in rows),'empty',sum(not r['target'] or not any(r['target'].values()) for r in rows))
for r in rows:print(json.dumps({k:r.get(k) for k in ['appearance_order','key','context','developer_comment','source','target']},ensure_ascii=False))
