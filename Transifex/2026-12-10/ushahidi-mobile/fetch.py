import json
from pathlib import Path
import requests
ROOT=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'};BASE='https://rest.api.transifex.com'
resources=['o:ushahidi:p:ushahidi-mobile:r:en','o:ushahidi:p:ushahidi-mobile:r:b35412e02404eae4111b87ef844f0478'];lang='l:sv'
def get_rows(res):
 out=[];url=BASE+'/resource_translations';params={'filter[resource]':res,'filter[language]':lang,'include':'resource_string'}
 while url:
  q=requests.get(url,headers=H,params=params,timeout=60);q.raise_for_status();d=q.json();included={x['id']:x['attributes'] for x in d.get('included',[]) if x['type']=='resource_strings'}
  for x in d['data']:
   rid=x.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=included.get(rid,{})
   out.append({'id':x['id'],'resource':res,'appearance_order':a.get('appearance_order'),'source':a.get('strings',{}),'context':a.get('context',''),'key':a.get('key'),'occurrences':a.get('occurrences'),'developer_comment':a.get('developer_comment'),'translation':x.get('attributes',{}).get('strings') or {},'reviewed':x.get('attributes',{}).get('reviewed',False),'proofread':x.get('attributes',{}).get('proofread',False),'finalized':x.get('attributes',{}).get('finalized',False),'origin':x.get('attributes',{}).get('origin')})
  url=d.get('links',{}).get('next');params=None
 return out
rows=[]
for res in resources:rows+=get_rows(res)
rows.sort(key=lambda x:(x['resource'],x.get('appearance_order') or 0))
(ROOT/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('rows',len(rows),'untranslated',sum(not any(v for v in x['translation'].values()) for x in rows),'reviewed',sum(x['reviewed'] for x in rows))
