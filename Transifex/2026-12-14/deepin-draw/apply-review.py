import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'rows.json').read_text()); fixes=[]
for path in sorted(D.glob('review-corrections-*.json')):
 fixes.extend(json.loads(path.read_text()))
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
updates={}; wanted={}
for f in fixes:
 copies=[x for x in rows if x['source']==f['source'] and x['context']==f['context']]
 for r in copies:
  if r['target']!=f['target']:
   updates.setdefault(r['resource'],[]).append({'type':'resource_translations','id':r['target_id'],'attributes':{'strings':{'other':f['target']}}})
  wanted[r['target_id']]=f['target']
print('updates',sum(map(len,updates.values())),'across',len(updates),'resources; reviewed unique entries',len(json.loads((D/'reviewed-unique-indexes.json').read_text())))
receipts=[]
for rid,data in updates.items():
 for i in range(0,len(data),50):
  resp=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data[i:i+50]},timeout=60)
  if not resp.ok: print(resp.status_code,resp.text);resp.raise_for_status()
  receipts.append({'resource':rid,'receipt':resp.json()})
(D/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2))
# Read back every entry in the project for a source-ordered snapshot.
resources=json.loads((D/'resources.json').read_text());allread=[]
for resource in resources:
 url='https://rest.api.transifex.com/resource_translations';resp=s.get(url,params={'filter[resource]':resource['id'],'filter[language]':'l:sv'},timeout=60);resp.raise_for_status();allread+=resp.json()['data']
 while resp.json().get('links',{}).get('next'):
  resp=s.get(resp.json()['links']['next'],timeout=60);resp.raise_for_status();allread+=resp.json()['data']
(D/'readback-snapshot.json').write_text(json.dumps(allread,ensure_ascii=False,indent=2))
readmap={x['id']:x['attributes']['strings'].get('other','') for x in allread};checks=[{'target_id':k,'expected':v,'actual':readmap.get(k,''),'match':readmap.get(k,'')==v} for k,v in wanted.items()]
(D/'readback-review-corrections.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
if not all(x['match'] for x in checks): raise SystemExit('readback mismatch')
for r in rows:r['target']=readmap.get(r['target_id'],r['target'])
(D/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('readback verified',len(checks),'/',len(wanted),'total rows snapshot',len(allread))
