import json
from pathlib import Path
import requests
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
PID='o:linuxdeepin:p:deepin-graphics-driver-manager'
def get(endpoint,params=None):
 u='https://rest.api.transifex.com/'+endpoint;out=[]
 while u:
  r=requests.get(u,headers=H,params=params,timeout=60);r.raise_for_status();d=r.json();out.extend(d.get('data',[]));u=d.get('links',{}).get('next');params=None
 return out
p=requests.get('https://rest.api.transifex.com/projects/'+PID,headers=H,timeout=60);p.raise_for_status();pr=p.json()['data'];pa=pr['attributes']
resources=get('resources',{'filter[project]':PID});rows=[]
for rr in resources:
 rid=rr['id'];ss=get('resource_strings',{'filter[resource]':rid});ts=get('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 for s in ss:
  t=tm.get(s['id']);sa=s['attributes'];ta=t['attributes'] if t else {};sv=ta.get('strings') or {}
  rows.append({'id':t['id'] if t else None,'resource':rid,'resource_name':rr['attributes'].get('name'),'source':(sa.get('strings')or{}).get('other') or sa.get('key',''),'target':sv.get('other') if isinstance(sv,dict) else sv,'reviewed':ta.get('reviewed'),'context':sa.get('context'),'comment':sa.get('developer_comment'),'occurrences':sa.get('occurrences')})
D.joinpath('current-before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
D.joinpath('project-status.json').write_text(json.dumps({'project':PID,'archived':pa.get('archived'),'modified':pa.get('datetime_modified'),'resources':len(resources),'strings':len(rows),'untranslated':sum(not r['target'] for r in rows)},ensure_ascii=False,indent=2)+'\n')
old=json.loads(Path('translations-ha164/Transifex/2026-12-07/Deepin-Graphics-Driver-Manager/reviewed-rows.json').read_text())
idx={r['id']:r for r in old}; matched=[r for r in rows if r['id'] in idx]
print('project',PID,'archived',pa.get('archived'),'resources',len(resources),'strings',len(rows),'empty',sum(not r['target'] for r in rows))
print('older proposals',len(old),'same IDs live',len(matched),'unchanged sources',sum(r['source']==idx[r['id']]['source'] for r in matched),'already translated live',sum(bool(r['target']) for r in matched))
for i,r in enumerate(rows,1):
 prev=idx.get(r['id']); prop=prev.get('target') if prev else None
 print(f"{i:02d}\t{r['resource_name']}\t{r['context']}\t{r['source']!r}\tlive={r['target']!r}\tprior={prop!r}")
