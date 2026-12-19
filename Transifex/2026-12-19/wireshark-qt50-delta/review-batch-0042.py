import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0042-current.json').read_text())
fixes = {2052: {'other': 'Öppnar dialogrutan med fångstfilens egenskaper för att visa eller redigera kommentarer på fångstnivå.'}, 2054: {'other': 'Visar allmän information, statusmeddelanden och information om expertmeddelandenas allvarlighetsgrad.'}, 2062: {'other': 'CHATT'}, 2068: {'other': 'Valt paket: %1 %2 '}, 2072: {'other': ' %1 tappade: %2 (%3 %)'}, 2075: {'other': ' %1  Inläsningstid: %2:%3.%4'}, 2077: {'other': 'Från zip-fil …'}, 2078: {'other': 'Från katalog …'}, 2079: {'other': 'Vald personlig profil …'}, 2081: {'other': 'Alla personliga profiler …'}, 2086: {'other': '… som %1'}, 2088: {'other': 'Stratoshark, analysator för systemanrop och loggar'}, 2093: {'other': 'Om du markerar det här alternativet sparas huvudfönstrets storlek, position och maximerade läge.'}}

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
(D/'batch-0042-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
