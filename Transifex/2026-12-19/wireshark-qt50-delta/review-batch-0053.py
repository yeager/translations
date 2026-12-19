import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0053-current.json').read_text())
fixes = {2607: {'other': 'Andel paket (%)'}, 2609: {'other': 'Andel byte (%)'}, 2612: {'other': 'Paket vid slutpunkten'}, 2613: {'other': 'Byte vid slutpunkten'}, 2614: {'other': 'Bit/s vid slutpunkten'}, 2616: {'other': '<small><i>Ett tips.</i></small>'}, 2622: {'other': 'Kopiera de kortnamn som används för protokollen.'}, 2623: {'other': 'Inaktivera oanvända protokoll'}, 2624: {'other': 'Inaktivera alla protokoll utom de listade.'}, 2626: {'other': 'Återaktivera protokoll som inaktiverades i den här dialogrutan.'}, 2631: {'other': 'Protokollens kortnamn'}, 2633: {'other': 'Inaktivera oanvända'}, 2637: {'other': 'Oanvända protokoll har inaktiverats.'}, 2643: {'other': 'Öppna inställningarna för %1 …'}}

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
(D/'batch-0053-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
