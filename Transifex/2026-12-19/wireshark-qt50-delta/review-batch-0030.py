import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0030-current.json').read_text())
fixes = {
1452: {'other': 'EtherType (hex):'},
1454: {'other': 'Protokollavkodaren som ska användas för varje ram'},
1455: {'other': 'IP-versionen som ska användas för det falska IP-huvudet'},
1456: {'other': 'Maximal storlek på ramarna i importfångstfilen (högst 256 KiB)'},
1457: {'other': 'Fälten som stöds är data, dir, time och seqno'},
1458: {'other': 'Fångstgruppen data saknas (använd (?<data>(…)))'},
1459: {'other': 'Importera från hexdump'},
1463: {'other': '<small>Välj en eller flera IMSI:er för att visa ett sekvensdiagram för paketflödet eller skapa ett visningsfilter.</small>'},
1464: {'other': 'Visa endast IMSI:er som matchar det aktuella visningsfiltret'},
1465: {'other': 'Begränsa till visningsfiltret'},
1468: {'other': 'Första ramen'},
1469: {'other': 'Sista ramen'},
1473: {'other': '<small>Hittade %1 IMSI:er. Dubbelklicka för att filtrera.</small>'},
1493: {'other': 'Trådbundet'},
1495: {'other': 'Rör'},
1496: {'other': 'Standardindata'},
1497: {'other': 'Bluetooth'},
}
T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; review = []; writes = 0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r = s.get(base + 'resource_strings/' + sid, timeout=45); r.raise_for_status()
 src = r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f'Source changed at row {row["order"]}')
 before = row['target']; wanted = fixes.get(row['order'], before)
 if wanted != before:
  r = s.patch(base + 'resource_translations/' + tid, json={'data': {'type': 'resource_translations', 'id': tid, 'attributes': {'strings': wanted}}}, timeout=60); r.raise_for_status(); writes += 1
 r = s.get(base + 'resource_translations/' + tid, timeout=45); r.raise_for_status()
 target = r.json()['data']['attributes'].get('strings') or {}
 if target != wanted: raise RuntimeError(f'Readback mismatch at row {row["order"]}')
 review.append({**row, 'before': before, 'target': target, 'changed': before != target, 'reviewed': True, 'transifex_reviewed_flag': False})
 print('verified', row['order'], flush=True)
(D / 'batch-0030-reviewed.json').write_text(json.dumps(review, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'reviewed': len(review), 'corrected': sum(r['changed'] for r in review), 'api_writes_verified': writes, 'review_flags_set': 0}, ensure_ascii=False))
