import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0064-current.json').read_text())
fixes = {3152: {'other': 'Nyttolast'}, 3154: {'other': 'Förlorade paket'}, 3156: {'other': 'Maximal jitter'}, 3157: {'other': 'Genomsnittlig jitter'}, 3162: {'other': 'Klockslag'}, 3167: {'other': 'Öppna analysfönstret för de valda strömmarna och lägg till dem där'}, 3168: {'other': 'Hitta den omvända ström som hör ihop med den valda framåtströmmen.'}, 3171: {'other': 'Minsta jitter'}, 3172: {'other': 'Alla åtgärder för framåt- och bakåtströmmar'}, 3175: {'other': 'Välj alla strömmar som bildar par i båda riktningarna'}, 3177: {'other': 'Hitta endast &oparade'}, 3181: {'other': 'Markera paketen i de valda strömmarna.'}, 3189: {'other': 'Gå till konfigurationspaket'}, 3190: {'other': 'Gå till konfigurationspaketet för denna ström.'}, 3194: {'other': 'Exportera strömmens nyttolast som rtpdump'}}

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
(D/'batch-0064-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
