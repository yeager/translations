import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0070-current.json').read_text())
fixes = {3511: {'other': '”%1” är föråldrat. Använd ”%2” i stället. Se avsnitt 6.4.8 i hjälpen för mer information.'}, 3514: {'other': '<small><i>Håll muspekaren över för att visa genvägar</i></small>'}, 3518: {'other': 'Välj SACK:er'}, 3523: {'other': 'Dra med musknappen nedtryckt.'}, 3525: {'other': 'Välj med musknappen.'}, 3526: {'other': 'zoomar'}, 3528: {'other': 'Välj vilka paket som ska användas och hur RTT ska samplas'}, 3529: {'other': 'Visa tur- och returtid mot sekvensnummer'}, 3531: {'other': 'Visa ett diagram över segmentlängd mot tid'}, 3533: {'other': 'Visa ett diagram över genomsnittligt antal skickade byte mot tid'}, 3534: {'other': 'Visa ett diagram över genomsnittligt antal kvitterade byte mot tid'}, 3536: {'other': 'Visa ett diagram över mottagningsfönstrets storlek mot tid'}, 3538: {'other': 'Visa ett diagram över utestående byte mot tid'}, 3539: {'other': 'Utestående byte'}}

T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; out=[]; writes=0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r=s.get(base+'resource_strings/'+sid,timeout=45);r.raise_for_status()
 src=r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f"Source changed at {row['order']}")
 before=row['target']; wanted=fixes.get(row['order'],before)
 r=s.get(base+'resource_translations/'+tid,timeout=45);r.raise_for_status();live=r.json()['data']['attributes'].get('strings') or {}
 if live not in (before,wanted): raise RuntimeError(f'Concurrent translation change at {row["order"]}')
 if wanted!=live:
  r=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);r.raise_for_status();writes+=1
 r=s.get(base+'resource_translations/'+tid,timeout=45);r.raise_for_status();target=r.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f"Readback mismatch at {row['order']}: {target!r}")
 out.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0070-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
