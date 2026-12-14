import json,requests
from pathlib import Path
D=Path(__file__).parent
p=json.loads((D/'live-snapshot.json').read_text())[0]
fixes=json.loads((D/'review-delta.json').read_text())
rows={x['key']:x for x in p['rows']}
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
data=[]
for f in fixes:
 r=rows[f['key']];data.append({'type':'resource_translations','id':r['target_id'],'attributes':{'strings':{'other':f['target']}}})
r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data},timeout=60)
if not r.ok: print(r.status_code,r.text);r.raise_for_status()
(D/'upload-receipt.json').write_text(json.dumps(r.json(),ensure_ascii=False,indent=2))
# read back the updated rows via the filtered collection
url='https://rest.api.transifex.com/resource_translations';resp=s.get(url,params={'filter[resource]':p['resource']['id'],'filter[language]':'l:sv'},timeout=60);resp.raise_for_status();allrows=resp.json()['data']
while resp.json().get('links',{}).get('next'):
 resp=s.get(resp.json()['links']['next'],timeout=60);resp.raise_for_status();allrows+=resp.json()['data']
byid={x['id']:x for x in allrows};checks=[]
for f in fixes:
 row=rows[f['key']];actual=byid[row['target_id']]['attributes']['strings']['other'];checks.append({**f,'actual':actual,'match':actual==f['target']})
(D/'readback.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
print('readback',sum(x['match'] for x in checks),'/',len(checks))
if not all(x['match'] for x in checks): raise SystemExit(1)
