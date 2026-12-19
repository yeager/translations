import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0052-current.json').read_text())
fixes = {2553: {'other': 'Ett profilnamn får inte innehålla följande tecken: %1'}, 2558: {'other': 'Kopierad från: %1'}, 2567: {'other': 'Åtgärdens förlopp'}, 2568: {'other': 'Visar förloppet för den aktuella bakgrundsuppgiften.'}, 2569: {'other': 'Förloppsindikator'}, 2570: {'other': 'Visar hur stor procentandel av uppgiften som har slutförts.'}, 2572: {'other': 'Stoppar den aktuella bakgrundsuppgiften.'}, 2574: {'other': 'Ingen fältreferens finns för textetiketter.'}, 2582: {'other': 'Alla markerade, synliga trädobjekt'}, 2587: {'other': 'Protokollsida på wikin'}, 2589: {'other': 'Märkningsregler…'}, 2590: {'other': 'Märk länkar'}, 2593: {'other': 'Aktivera färgregel'}, 2594: {'other': 'Inaktivera färgregel'}, 2597: {'other': 'Wikisida för %1'}, 2598: {'other': '<p>Wiresharks wiki underhålls av gemenskapen.</p><p>Sidan du tänker öppna kan vara utmärkt, ofullständig, felaktig eller saknas helt.</p><p>Vill du gå vidare till wikin?</p>'}}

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
(D/'batch-0052-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
