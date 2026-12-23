import json,pathlib,requests
D=pathlib.Path(__file__).parent;token=next(x.split('=',1)[1].strip().strip('"\'') for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def all(ep):
 u='https://rest.api.transifex.com/'+ep;out=[]
 while u:
  r=s.get(u,timeout=60);r.raise_for_status();d=r.json();out+=d.get('data',[]);u=d.get('links',{}).get('next')
 return out
pid='o:azahar:p:azahar';p=s.get('https://rest.api.transifex.com/projects/'+pid,timeout=60);p.raise_for_status();project=p.json()['data'];resources=all('resources?filter%5Bproject%5D='+pid);src=[];tr=[]
for res in resources:
 src+=all('resource_strings?filter%5Bresource%5D='+res['id'])
 tr+=all('resource_translations?filter%5Bresource%5D='+res['id']+'&filter%5Blanguage%5D=l%3Asv')
sm={x['id']:x for x in src};tm={x['relationships']['resource_string']['data']['id']:x for x in tr}; rows=[]
for x in src:
 y=tm.get(x['id']);a=x['attributes'];ta=(y or {}).get('attributes',{});rows.append({'resource':x['relationships']['resource']['data']['id'],'id':x['id'],'target_id':(y or {}).get('id'),'key':a.get('key'),'context':a.get('context'),'developer_comment':a.get('developer_comment'),'source_forms':a.get('strings',{}),'target_forms':ta.get('strings',{}),'reviewed':ta.get('reviewed'),'proofread':ta.get('proofread')})
for name,data in [('project.json',project),('resources.json',resources),('source-strings.json',src),('translations-live.json',tr),('rows-live.json',rows)]: (D/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':project['attributes']['name'],'resources':len(resources),'sources':len(src),'translations':len(tr),'empty':sum(not any((v or '').strip() for v in x['target_forms'].values()) for x in rows),'reviewed':sum(bool(x['reviewed']) for x in rows),'resource_names':[x['attributes']['name'] for x in resources]},ensure_ascii=False))
