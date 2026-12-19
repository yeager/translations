import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0035-current.json').read_text())
fixes = {1701: {'other': 'Visa kolumnen för RX-databyte'}, 1702: {'other': 'Visa kolumnen för RX-dataramar/databyte'}, 1703: {'other': 'Visa kolumnen för RX-datahastighet'}, 1704: {'other': 'Visa kolumnen för NCF ramar'}, 1705: {'other': 'Visa kolumnen för NCF antal'}, 1706: {'other': 'Visa kolumnen för NCF byte'}, 1707: {'other': 'Visa kolumnen för NCF ramar/byte'}, 1708: {'other': 'Visa kolumnen för NCF antal/byte'}, 1709: {'other': 'Visa kolumnen för NCF ramar/antal'}, 1710: {'other': 'Visa kolumnen för NCF ramar/antal/byte'}, 1711: {'other': 'Visa kolumnen för SM ramar'}, 1712: {'other': 'Visa kolumnen för SM byte'}, 1713: {'other': 'Visa kolumnen för SM ramar/byte'}, 1714: {'other': 'Visa kolumnen för SM hastighet'}, 1715: {'other': 'Visa kolumnen för RST ramar'}, 1716: {'other': 'Visa kolumnen för RST byte'}, 1717: {'other': 'Visa kolumnen för RST ramar/byte'}, 1718: {'other': 'Visa kolumnen för RST hastighet'}, 1719: {'other': 'Visa kolumnen för NAK ramar'}, 1720: {'other': 'Visa kolumnen för NAK antal'}, 1721: {'other': 'Visa kolumnen för NAK byte'}, 1722: {'other': 'Visa kolumnen för NAK ramar/antal'}, 1723: {'other': 'Visa kolumnen för NAK antal/byte'}, 1724: {'other': 'Visa kolumnen för NAK ramar/byte'}, 1725: {'other': 'Visa kolumnen för NAK ramar/antal/byte'}, 1726: {'other': 'Visa kolumnen för NAK hastighet'}, 1727: {'other': 'Visa kolumnen för ACK ramar'}, 1728: {'other': 'Visa kolumnen för ACK byte'}, 1729: {'other': 'Visa kolumnen för ACK ramar/byte'}, 1730: {'other': 'Visa kolumnen för ACK hastighet'}, 1731: {'other': 'Visa kolumnen för CREQ ramar'}, 1732: {'other': 'Visa kolumnen för CREQ byte'}, 1733: {'other': 'Visa kolumnen för CREQ ramar/byte'}, 1734: {'other': 'Visa kolumnen för CREQ hastighet'}, 1737: {'other': 'Visa kolumnen för NCF hastighet'}, 1735: {'other': 'Anpassa kolumnernas bredd automatiskt efter innehållet'}, 1736: {'other': 'Anpassa kolumnernas bredd efter innehållet'}, 1738: {'other': 'Det gick inte att ansluta statistiken för LBT-RU till uttaget'}, 1745: {'other': 'Första ramen'}, 1746: {'other': 'Sista ramen'}, 1748: {'other': 'Skapa statistiken på nytt med det här visningsfiltret'}}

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
(D/'batch-0035-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
