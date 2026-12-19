import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0095-current.json').read_text())
fixes = {4701: {'other': 'Visa pakettider som sekunder sedan det föregående fångade paketet.'}, 4703: {'other': 'Visa pakettider som sekunder sedan det föregående visade paketet.'}, 4704: {'other': 'Visa pakettider som UTC-datum och klockslag.'}, 4705: {'other': 'Visa pakettider som UTC-år, dag på året och klockslag.'}, 4706: {'other': 'Visa pakettider som klockslag i UTC.'}, 4708: {'other': 'Använd den tidsprecision som anges i fångstfilen.'}, 4718: {'other': 'Visa namn på kända MAC-adresser. Uppslagningen använder en lokal databas.'}, 4720: {'other': 'Visa namn på kända IPv4-, IPv6- och IPX-adresser. Uppslagningen kan generera nätverkstrafik.'}, 4722: {'other': 'Visa namn på kända TCP-, UDP- och SCTP-tjänster. Uppslagningen kan generera trafik på vissa system.'}}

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
(D/'batch-0095-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
