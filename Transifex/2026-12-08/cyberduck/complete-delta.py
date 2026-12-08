import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.load(open(D/'current.json'));targets={'Transfer files while listing folders':'Överför filer medan mapparnas innehåll läses in'}
updates=[]
for x in rows:
 if x['source'] in targets and not x['translation']:
  updates.append({'id':x['id'],'resource':x['resource'],'source':x['source'],'target':targets[x['source']]})
print('empty rows to complete',len(updates))
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
for x in updates:
 u='https://rest.api.transifex.com/resource_translations/'+x['id'];d={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}};r=requests.patch(u,headers=H,json=d,timeout=60);r.raise_for_status()
 rr=requests.get(u,headers=H,timeout=60);rr.raise_for_status();attrs=rr.json()['data']['attributes'];x['readback']=attrs.get('strings',{}).get('other');x['reviewed']=attrs.get('reviewed')
 if x['readback']!=x['target']:raise RuntimeError('readback mismatch '+x['id'])
(D/'delta-updates.json').write_text(json.dumps(updates,ensure_ascii=False,indent=2)+'\n')
# Update current record to reflect live response; maintain prior-reviewed annotations.
for x in rows:
 live=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=H,timeout=60) if x['source']=='Transfer files while listing folders' and not x['translation'] else None
 if live:
  live.raise_for_status();x['translation']=live.json()['data']['attributes'].get('strings',{}).get('other');x['reviewed']=live.json()['data']['attributes'].get('reviewed')
(D/'current-final.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('verified changes',len(updates),'full rows',len(rows),'untranslated',sum(not x['translation'] for x in rows))
