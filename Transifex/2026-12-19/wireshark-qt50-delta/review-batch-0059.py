import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0059-current.json').read_text())
fixes = {2904: {'other': 'Spara tabellen som …'}, 2906: {'other': 'Vanlig text (*.txt)'}, 2911: {'other': '%1 statistik över svarstidsfördröjning'}, 2916: {'other': 'Genomsnittlig SRT'}, 2920: {'other': 'Kasserade svar'}, 2923: {'other': '<small><i>Välj ett program och en version och ange vid behov ett filter. Tryck sedan på Verkställ.</i></small>'}, 2926: {'other': 'Svarstider för DCE-RPC-tjänster'}, 2927: {'other': 'Svarstider för ONC-RPC-tjänster'}, 2933: {'other': 'PKCS #11-leverantörsbibliotek.'}, 2937: {'other': 'Inga nya PKCS #11-enheter eller nycklar hittades. Överväg att lägga till en PKCS #11-leverantör.'}, 2942: {'other': 'Nyckeln kunde inte läggas till: %1'}, 2949: {'other': 'PKCS #11-leverantör %1 kommer att tas bort efter nästa omstart.'}}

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
(D/'batch-0059-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
