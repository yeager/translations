import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0037-current.json').read_text())
fixes = {1804: {'other': 'Töm listan med alla poster.'}, 1810: {'other': 'Den här profilen har inga egna poster att ta bort.'}, 1814: {'other': 'LTE/NR MAC-statistik'}, 1817: {'other': '3GPP MAC-statistik (%1 UE:er, %2 ramar)'}, 1822: {'other': 'Dra med musknappen.'}, 1824: {'other': 'Välj med musknappen.'}, 1825: {'other': 'zoomningar'}, 1820: {'other': '<html><head/><body>\n\n<h3>Tidsbesparande tangentbordsgenvägar</h3>\n<table><tbody>\n\n<tr><th>+</th><td>Zooma in</td></th>\n<tr><th>-</th><td>Zooma ut</td></th>\n<tr><th>0</th><td>Återställ grafen till sitt ursprungliga läge</td></th>\n\n<tr><th>→</th><td>Flytta åt höger 10 bildpunkter</td></th>\n<tr><th>←</th><td>Flytta åt vänster 10 bildpunkter</td></th>\n<tr><th>↑</th><td>Flytta uppåt 10 bildpunkter</td></th>\n<tr><th>↓</th><td>Flytta nedåt 10 bildpunkter</td></th>\n<tr><th><i>Skift+</i>→</th><td>Flytta åt höger 1 bildpunkt</td></th>\n<tr><th><i>Skift+</i>←</th><td>Flytta åt vänster 1 bildpunkt</td></th>\n<tr><th><i>Skift+</i>↑</th><td>Flytta uppåt 1 bildpunkt</td></th>\n<tr><th><i>Skift+</i>↓</th><td>Flytta nedåt 1 bildpunkt</td></th>\n\n<tr><th>g</th><td>Gå till paketet under markören</td></th>\n\n<tr><th>z</th><td>Växla mellan att dra och zooma med musen</td></th>\n<tr><th>t</th><td>Växla mellan fångstens och sessionens starttid</td></th>\n<tr><th>Mellanslag</th><td>Visa/dölj hårkorset</td></th>\n\n</tbody></table>\n</body></html>'}}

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
(D/'batch-0037-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
