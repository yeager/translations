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
rid='o:qgis:p:QGIS:r:release-4_4-qgis-application'
resource=S.get('https://rest.api.transifex.com/resources/'+rid,timeout=60);resource.raise_for_status()
strings=getall('resource_strings',{'filter[resource]':rid})
translations=getall('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv','include':'resource_string'})
sources={x['id']:x for x in strings};rows=[]
for t in translations:
 sid=t.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');src=sources.get(sid)
 if not src:raise ValueError('missing source '+str(sid))
 rows.append({'translation_id':t['id'],'string_id':sid,'source':(src['attributes'].get('strings')or{}).get('other',''),'target':(t['attributes'].get('strings')or{}).get('other',''),'context':src['attributes'].get('developer_comment') or src['attributes'].get('key') or '', 'key':src['attributes'].get('key'),'reviewed':t['attributes'].get('reviewed',False),'proofread':t['attributes'].get('proofread',False),'fuzzy':t['attributes'].get('fuzzy',False)})
D.joinpath('resource.json').write_text(json.dumps(resource.json()['data'],ensure_ascii=False,indent=2)+'\n')
with gzip.open(D/'live-rows.json.gz','wt',encoding='utf-8') as f:json.dump(rows,f,ensure_ascii=False,separators=(',',':'))
missing=[x for x in rows if not x['target']]
print('RESOURCE',rid,'SOURCE_COUNT',len(strings),'TRANSLATIONS',len(rows),'EMPTY',len(missing),'REVIEWED',sum(x['reviewed'] for x in rows))
for i,r in enumerate(missing):print(json.dumps({'index':i,**r},ensure_ascii=False))
