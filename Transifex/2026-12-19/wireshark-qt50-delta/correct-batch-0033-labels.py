import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0033-reviewed.json').read_text())
fixes = {1605: {'other': 'Visa kolumnen för dataramar'}, 1606: {'other': 'Visa kolumnen för databyte'}, 1607: {'other': 'Visa kolumnen för dataramar/databyte'}, 1608: {'other': 'Visa kolumnen för RX-dataramar'}, 1609: {'other': 'Visa kolumnen för RX-databyte'}, 1610: {'other': 'Visa kolumnen för RX-dataramar/databyte'}, 1611: {'other': 'Visa kolumnen för NCF ramar'}, 1612: {'other': 'Visa kolumnen för NCF byte'}, 1613: {'other': 'Visa kolumnen för NCF antal'}, 1614: {'other': 'Visa kolumnen för datahastighet'}, 1615: {'other': 'Visa kolumnen för RX-datahastighet'}, 1616: {'other': 'Visa kolumnen för NCF ramar/byte'}, 1617: {'other': 'Visa kolumnen för NCF antal/byte'}, 1618: {'other': 'Visa kolumnen för NCF ramar/antal'}, 1619: {'other': 'Visa kolumnen för NCF ramar/antal/byte'}, 1620: {'other': 'Visa kolumnen för NCF hastighet'}, 1621: {'other': 'Visa kolumnen för SM ramar'}, 1622: {'other': 'Visa kolumnen för SM byte'}, 1623: {'other': 'Visa kolumnen för SM ramar/byte'}, 1624: {'other': 'Visa kolumnen för SM hastighet'}}

T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; out=[]; writes=0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r=s.get(base+'resource_strings/'+sid,timeout=45);r.raise_for_status()
 src=r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f"Source changed at {row['order']}")
 before=row.get('before',row['target']); wanted=fixes.get(row['order'],row['target'])
 if wanted!=row['target']:
  r=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);r.raise_for_status();writes+=1
 r=s.get(base+'resource_translations/'+tid,timeout=45);r.raise_for_status();target=r.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f"Readback mismatch at {row['order']}: {target!r}")
 out.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0033-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
