import json
from pathlib import Path
import requests
D=Path(__file__).parent
rid='o:openxcom:p:openxcom-mods:r:commendations-mod'
config={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  key,value=line.split('=',1);config[key]=value.strip().strip('"\'')
s=requests.Session();s.headers.update({'Authorization':'Bearer '+config['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def get_all(endpoint,params):
 url='https://rest.api.transifex.com/'+endpoint;out=[]
 while url:
  response=s.get(url,params=params,timeout=90);response.raise_for_status();body=response.json();out.extend(body['data']);url=body.get('links',{}).get('next');params=None
 return out
resources=get_all('resources',{'filter[project]':'o:openxcom:p:openxcom-mods'})
resource=next(x for x in resources if x['id']==rid)
strings=get_all('resource_strings',{'filter[resource]':rid})
translations=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
tmap={x['relationships']['resource_string']['data']['id']:x for x in translations}
rows=[]
for src in sorted(strings,key=lambda x:x['attributes'].get('appearance_order',0)):
 a=src['attributes'];tr=tmap.get(src['id']);ta=tr.get('attributes',{}) if tr else {}
 rows.append({'string_id':src['id'],'translation_id':tr['id'] if tr else None,'appearance_order':a.get('appearance_order'),'key':a.get('key'),'context':a.get('context') or '', 'developer_comment':a.get('developer_comment'),'occurrences':a.get('occurrences'),'source':a.get('strings'),'target':ta.get('strings'),'reviewed':ta.get('reviewed',False),'proofread':ta.get('proofread',False)})
(D/'resource.json').write_text(json.dumps(resource,ensure_ascii=False,indent=2)+'\n')
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
with (D/'inventory.txt').open('w',encoding='utf-8') as f:
 for r in rows:f.write(json.dumps({k:r.get(k) for k in ['appearance_order','key','context','developer_comment','source','target']},ensure_ascii=False)+'\n')
print('resource',rid,'strings',len(strings),'targets',sum(bool(r['target'] and any(r['target'].values())) for r in rows),'empty',sum(not r['target'] or not any(r['target'].values()) for r in rows),'reviewed',sum(r['reviewed'] for r in rows))
