import gzip,json,time,requests
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
S=requests.Session();S.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'})
def getall(path,params):
 u='https://rest.api.transifex.com/'+path;out=[]
 while u:
  for attempt in range(6):
   r=S.get(u,params=params,timeout=90)
   if r.status_code not in (429,500,502,503,504):r.raise_for_status();break
   time.sleep(min(2**attempt,20))
  x=r.json();out.extend(x['data']);u=x.get('links',{}).get('next');params=None
 return out
pid='o:scribus:p:scribus';resources=getall('resources',{'filter[project]':pid});rows=[]
for res in resources:
 rid=res['id'];strings=getall('resource_strings',{'filter[resource]':rid});translations=getall('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv','include':'resource_string'});srcs={x['id']:x for x in strings}
 for t in translations:
  sid=t.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');src=srcs.get(sid)
  if not src:raise ValueError('missing source '+str(sid))
  rows.append({'translation_id':t['id'],'string_id':sid,'resource_id':rid,'resource':res['attributes'].get('name'),'source':(src['attributes'].get('strings')or{}).get('other',''),'target':(t['attributes'].get('strings')or{}).get('other',''),'context':src['attributes'].get('developer_comment') or src['attributes'].get('key') or '', 'key':src['attributes'].get('key'),'reviewed':t['attributes'].get('reviewed',False),'proofread':t['attributes'].get('proofread',False),'fuzzy':t['attributes'].get('fuzzy',False)})
D.joinpath('resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2)+'\n')
with gzip.open(D/'live-rows.json.gz','wt',encoding='utf-8') as f:json.dump(rows,f,ensure_ascii=False,separators=(',',':'))
missing=[r for r in rows if not r['target']]
print('PROJECT',pid,'resources',len(resources),'translations',len(rows),'empty',len(missing),'reviewed',sum(r['reviewed'] for r in rows))
for x in missing:print(json.dumps(x,ensure_ascii=False))
