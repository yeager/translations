import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0038-current.json').read_text())
fixes = {1855: {'other': 'Växla mellan att dra och zooma med musen'}, 1858: {'other': 'Visa/dölj hårkorset'}, 1864: {'other': 'Gå till paketet under markören'}, 1866: {'other': 'Zooma in längs X-axeln'}, 1868: {'other': 'Zooma ut längs Y-axeln'}, 1870: {'other': 'Zooma in längs Y-axeln'}, 1872: {'other': 'Zooma ut längs X-axeln'}, 1874: {'other': 'Byt riktning (växla mellan UL och DL)'}, 1878: {'other': '%1 RLC-graf (UE=%2 kan=%3%4 %5 - %6)'}, 1881: {'other': '%1 %2 (%3s sekv %4 längd %5)'}, 1895: {'other': 'Inkludera SR-ramar i filtret'}, 1896: {'other': 'Inkludera RACH-ramar i filtret'}}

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
(D/'batch-0038-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
