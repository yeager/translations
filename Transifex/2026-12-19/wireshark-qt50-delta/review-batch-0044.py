import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0044-current.json').read_text())
fixes = {2152: {'other': 'OK'}, 2160: {'other': 'Provlängd'}, 2162: {'other': 'Första paketet'}, 2163: {'other': 'Sista paketet'}, 2164: {'other': 'Förfluten tid'}, 2166: {'other': 'Totalt per tjänsteindikator (SI)'}, 2167: {'other': 'SI'}, 2169: {'other': 'MSU/s'}, 2174: {'other': 'Totalt antal MSU'}, 2176: {'other': 'Genomsnittligt antal byte/MSU'}, 2177: {'other': 'Genomsnittligt antal byte/s'}, 2178: {'other': 'UDP-strömmar för multicast'}, 2185: {'other': 'Genomsnittlig bandbredd (b/s)'}, 2186: {'other': 'Maximal bandbredd (b/s)'}, 2187: {'other': 'Maximal paketlast'}, 2188: {'other': 'Larm för paketlast'}, 2189: {'other': 'Maximalt antal buffertar (B)'}, 2191: {'other': 'Mätintervall för paketlast (ms):'}, 2192: {'other': 'Larmgräns för paketlast (paket):'}, 2193: {'other': 'Larmgräns för buffert (B):'}, 2194: {'other': 'Hastighetsgräns för tom ström (kb/s):'}, 2195: {'other': 'Total hastighetsgräns för tomma strömmar (kb/s):'}, 2196: {'other': 'Intervallet för paketlast måste vara mellan 1 och 1000. '}, 2197: {'other': 'Larmgränsen för paketlast är ogiltig. '}, 2198: {'other': 'Larmgränsen för bufferten är ogiltig. '}, 2199: {'other': 'Hastighetsgränsen för tom ström ska vara mellan 1 och 10000000. '}, 2200: {'other': 'Den totala hastighetsgränsen för tomma strömmar ska vara mellan 1 och 10000000. '}}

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
(D/'batch-0044-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
