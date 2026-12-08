import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
rows=json.loads((D/'review-proposal.json').read_text())
project_url='https://rest.api.transifex.com/projects/o:linuxdeepin:p:deepin-repair'
project=requests.get(project_url,headers=H,timeout=60);project.raise_for_status();project_data=project.json()['data']
if project_data['attributes'].get('archived') is True:
 (D/'project-api-state.json').write_text(json.dumps({'project':project_data,'archived':True,'writable':False},ensure_ascii=False,indent=2)+'\n')
 print('Project is archived; no translation writes attempted.')
 raise SystemExit(0)
base='https://rest.api.transifex.com/resource_translations'
def get_resource(rid):
 out=[];url=base;params={'filter[resource]':rid,'filter[language]':'l:sv'}
 while url:
  r=requests.get(url,headers=H,params=params,timeout=60);r.raise_for_status();j=r.json();out.extend(j['data']);url=j.get('links',{}).get('next');params=None
 return out
# Refresh each resource and refuse to replace any non-empty translation unless already the reviewed target.
initial={}
for rid in sorted({x['resource'] for x in rows}):
 for x in get_resource(rid): initial[x['id']]=x
for row in rows:
 d=initial.get(row['id'])
 if not d: raise SystemExit('Missing live row '+row['id'])
 current=((d['attributes'].get('strings') or {}).get('other'))
 if current not in (None,'',row['proposed']): raise SystemExit(f"Refusing overwrite for non-empty row {row['id']}: {current!r}")
changes=[x for x in rows if ((initial[x['id']]['attributes'].get('strings') or {}).get('other'))!=x['proposed']]
responses=[]
for rid in sorted({x['resource'] for x in changes}):
 group=[x for x in changes if x['resource']==rid]
 for start in range(0,len(group),80):
  batch=group[start:start+80]
  payload={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['proposed']}}} for x in batch]}
  r=requests.patch(base,headers=H,json=payload,timeout=120)
  responses.append({'resource':rid,'batch_start':start+1,'batch_size':len(batch),'http_status':r.status_code,'response':r.json() if r.content else None})
  r.raise_for_status();time.sleep(.4)
(D/'write-response.json').write_text(json.dumps(responses,ensure_ascii=False,indent=2)+'\n')
# Exact readback after all writes.
verified=[]
for rid in sorted({x['resource'] for x in rows}):
 for d in get_resource(rid):
  a=d['attributes'];verified.append({'id':d['id'],'resource':rid,'translation':(a.get('strings') or {}).get('other'),'reviewed':a.get('reviewed')})
by_id={x['id']:x for x in verified};result=[]
for x in rows:
 y=by_id.get(x['id'])
 if not y or y['translation']!=x['proposed']:raise SystemExit('Readback mismatch '+x['id'])
 result.append({**x,'readback':y['translation'],'reviewed_after_translation':y['reviewed'],'matches_expected':True})
(D/'readback.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('PATCH batches:',len(responses),'changed rows:',len(changes),'exact readbacks:',len(result),'review flags true:',sum(y['reviewed_after_translation'] is True for y in result))
