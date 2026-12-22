import json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'})
def all(ep,params=None):
 u='https://rest.api.transifex.com/'+ep; out=[]
 while u:
  r=s.get(u,params=params if '?' not in u else None,timeout=60); r.raise_for_status(); d=r.json(); out.extend(d.get('data',[])); u=d.get('links',{}).get('next'); params=None
 return out
pid='o:librepcb:p:librepcb-application'
project=s.get('https://rest.api.transifex.com/projects/'+pid,timeout=30); project.raise_for_status(); p=project.json()['data']
resources=all('resources',{'filter[project]':pid}); src=[]; tr=[]
for res in resources:
 src += all('resource_strings',{'filter[resource]':res['id']})
 tr += all('resource_translations',{'filter[resource]':res['id'],'filter[language]':'l:sv'})
D.joinpath('project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2))
D.joinpath('resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2))
D.joinpath('source-strings.json').write_text(json.dumps(src,ensure_ascii=False,indent=2))
D.joinpath('translations-live.json').write_text(json.dumps(tr,ensure_ascii=False,indent=2))
sm={x['id']:x for x in src}; tm={x['relationships']['resource_string']['data']['id']:x for x in tr}; rows=[]
for x in src:
 y=tm.get(x['id']); a=x['attributes']; ta=(y or {}).get('attributes',{})
 rows.append({'resource':x['relationships']['resource']['data']['id'],'id':x['id'],'target_id':(y or {}).get('id'),'key':a.get('key'),'context':a.get('context'),'developer_comment':a.get('developer_comment'),'source_forms':a.get('strings',{}),'target_forms':ta.get('strings',{}),'reviewed':ta.get('reviewed'),'proofread':ta.get('proofread')})
D.joinpath('rows-live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('resources',len(resources),'sources',len(src),'targets',len(tr),'empty',sum(not any((v or '').strip() for v in x['target_forms'].values()) for x in rows),'reviewed',sum(bool(x['reviewed']) for x in rows))
