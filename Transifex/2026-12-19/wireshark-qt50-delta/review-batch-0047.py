import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0047-current.json').read_text())
fixes = {2301: {'other': 'Ändra kolumnens bredd …'}, 2313: {'other': '%1 kan bara sorteras när högst %2 rader visas. Öka cachens storlek i layoutinställningarna'}, 2319: {'other': 'Visade'}, 2323: {'other': 'Inkludera även beroende paket'}, 2324: {'other': 'Inkludera även de paket som behövs för att sätta samman de visade paketen'}, 2325: {'other': 'Från första till sista markerade paketet'}, 2333: {'other': 'Paketet är fäst men har aggregerats med en senare rad med samma nyckel.'}, 2341: {'other': 'Duplicera de markerade diagrammen.'}, 2342: {'other': 'Flytta de markerade diagrammen uppåt.'}, 2343: {'other': 'Flytta de markerade diagrammen nedåt.'}, 2344: {'other': 'Töm listan med alla diagram.'}, 2338: {'other': '<html><head/><body>\n\n<h3>Tidsbesparande kortkommandon</h3>\n<table><tbody>\n\n<tr><th>+</th><td>Zooma in</td></th>\n<tr><th>-</th><td>Zooma ut</td></th>\n<tr><th>x</th><td>Zooma in längs X-axeln</td></th>\n<tr><th>X</th><td>Zooma ut längs X-axeln</td></th>\n<tr><th>y</th><td>Zooma in längs Y-axeln</td></th>\n<tr><th>Y</th><td>Zooma ut längs Y-axeln</td></th>\n<tr><th>0</th><td>Återställ diagrammet till ursprungsläget</td></th>\n\n<tr><th>→</th><td>Flytta höger 10 bildpunkter</td></th>\n<tr><th>←</th><td>Flytta vänster 10 bildpunkter</td></th>\n<tr><th>↑</th><td>Flytta upp 10 bildpunkter</td></th>\n<tr><th>↓</th><td>Flytta ned 10 bildpunkter</td></th>\n<tr><th><i>Skift+</i>→</th><td>Flytta höger 1 pixel</td></th>\n<tr><th><i>Skift+</i>←</th><td>Flytta vänster 1 pixel</td></th>\n<tr><th><i>Skift+</i>↑</th><td>Flytta upp 1 pixel</td></th>\n<tr><th><i>Skift+</i>↓</th><td>Flytta ned 1 pixel</td></th>\n<tr><th><i>Alt+</i>→</th><td>Flytta höger 100 bildpunkter</td></th>\n<tr><th><i>Alt+</i>←</th><td>Flytta vänster 100 bildpunkter</td></th>\n<tr><th><i>Alt+</i>↑</th><td>Flytta upp 100 bildpunkter</td></th>\n<tr><th><i>Alt+</i>↓</th><td>Flytta ned 100 bildpunkter</td></th>\n\n<tr><th>g</th><td>Gå till paketet under markören</td></th>\n\n<tr><th>t</th><td>Växla tidsursprung</td></th>\n<tr><th>Mellanslag</th><td>Visa/dölj hårkorset</td></th>\n<tr><th>a</th><td>Visa/dölj den övre axeln</td></th>\n\n</tbody></table>\n</body></html>'}}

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
(D/'batch-0047-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
