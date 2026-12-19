import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0034-current.json').read_text())
fixes = {1653: {'other': 'RST-ramar/byte'}, 1660: {'other': 'RST-orsak'}, 1667: {'other': 'SQN/orsak'}, 1669: {'other': 'Adress/transporttyp'}, 1673: {'other': 'NAK-ramar/antal'}, 1674: {'other': 'NAK-antal/byte'}, 1675: {'other': 'NAK-ramar/byte'}, 1676: {'other': 'NAK-ramar/antal/byte'}, 1680: {'other': 'ACK-ramar/byte'}, 1684: {'other': 'CREQ-ramar/byte'}, 1690: {'other': 'Skapa statistiken på nytt med det här visningsfiltret'}, 1698: {'other': 'Visa kolumnen för dataramar/databyte'}, 1696: {'other': 'Visa kolumnen för dataramar'}, 1697: {'other': 'Visa kolumnen för databyte'}, 1699: {'other': 'Visa kolumnen för datahastighet'}, 1700: {'other': 'Visa kolumnen för RX-dataramar'}}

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
(D/'batch-0034-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
