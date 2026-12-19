import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0045-current.json').read_text())
fixes = {2201: {'other': '%1 strömmar, genomsnittlig bandbredd: %2 b/s, maximal bandbredd: %3 b/s, maximal paketlast: %4 / %5 ms, maximal buffert: %6 B'}, 2222: {'other': 'Layout:'}, 2232: {'other': 'Grupppanel'}, 2238: {'other': 'Grupppanel'}, 2240: {'other': '<html><head/><body><p>Ersätt tecken utanför ASCII och blanktecken med escape-sekvenser</p></body></html>'}, 2247: {'other': 'Ersätt kalkylbladsformler'}, 2248: {'other': '<html><head/><body><p>Ersätt blanktecken (tabbar, radbrytningar osv.) med escape-sekvenser enligt C</p></body></html>'}, 2249: {'other': 'Ersätt blanktecken med escape-sekvenser'}, 2250: {'other': 'Grupppanel'}}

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
(D/'batch-0045-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
