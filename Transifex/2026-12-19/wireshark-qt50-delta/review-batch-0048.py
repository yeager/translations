import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0048-current.json').read_text())
fixes = {2355: {'other': 'Flytta åt vänster 10 bildpunkter'}, 2357: {'other': 'Flytta åt höger 10 bildpunkter'}, 2363: {'other': 'Flytta åt vänster 1 bildpunkt'}, 2365: {'other': 'Flytta åt höger 1 bildpunkt'}, 2370: {'other': 'Flytta upp 100 bildpunkter'}, 2372: {'other': 'Flytta åt vänster 100 bildpunkter'}, 2374: {'other': 'Flytta åt höger 100 bildpunkter'}, 2376: {'other': 'Flytta ned 100 bildpunkter'}, 2381: {'other': 'Tidsreferens'}, 2384: {'other': 'Logaritmisk skala'}, 2387: {'other': 'Visa/dölj hårkorset'}, 2390: {'other': 'Visa/dölj den övre axeln'}, 2393: {'other': 'Visa/dölj förklaringen'}, 2394: {'other': 'Zooma in längs X-axeln'}, 2396: {'other': 'Zooma ut längs X-axeln'}, 2398: {'other': 'Zooma in längs Y-axeln'}, 2400: {'other': 'Zooma ut längs Y-axeln'}}

T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; out=[]; writes=0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r=s.get(base+'resource_strings/'+sid,timeout=45);r.raise_for_status()
 src=r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f"Source changed at {row['order']}")
 before=row['target']; wanted=fixes.get(row['order'],before)
 if wanted!=before:
  r=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);r.raise_for_status();writes+=1
 r=s.get(base+'resource_translations/'+tid,timeout=45);r.raise_for_status();target=r.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f"Readback mismatch at {row['order']}: {target!r}")
 out.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0048-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
