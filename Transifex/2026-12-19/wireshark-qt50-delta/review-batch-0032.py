import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0032-current.json').read_text())
fixes = {
1552: {'other': 'Sök efter genvägar'},
1553: {'other': 'Skriv ut genvägslistan'},
1560: {'other': 'Adress/transporttyp'},
1563: {'other': 'Dataramar/databyte'},
1567: {'other': 'RX-dataramar/databyte'},
1572: {'other': 'NCF-ramar/byte'},
1573: {'other': 'Antal NCF/byte'},
1574: {'other': 'NCF-ramar/antal'},
1575: {'other': 'NCF-ramar/antal/byte'},
1579: {'other': 'SM-ramar/byte'},
1586: {'other': 'Sekvensnummer för transporten'},
1591: {'other': 'SQN/orsak'},
1597: {'other': 'NAK-sekvensnummer för transporten'},
1599: {'other': 'Skapa statistiken på nytt med det här visningsfiltret'},
}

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
(D/'batch-0032-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
