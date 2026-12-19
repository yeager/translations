import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0067-current.json').read_text())
fixes = {3311: {'other': '<small><i>Välj ett kommando och ange vid behov ett filter. Tryck sedan på Verkställ.</i></small>'}, 3313: {'other': 'Svarstider för SCSI-tjänster'}, 3314: {'other': 'Paketnummer'}, 3315: {'other': '<html><head/><body><p>Sök i paketlistans infokolumn, de avkodade fälten i trädvyn eller paketdata som konverterats till ASCII i hexvyn.</p></body></html>'}, 3320: {'other': '<html><head/><body><p>Sök efter strängar med smala (UTF-8 och ASCII) eller breda (UTF-16) tecken.</p></body></html>'}, 3326: {'other': '<html><head/><body><p>Sök efter nästa förekomst i det aktuella paketet innan sökningen fortsätter till nästa paket.</p></body></html>'}, 3330: {'other': '<html><head/><body><p>Sök efter data med visningsfiltersyntax (t.ex. ip.addr==10.1.1.1), en hexadecimal sträng (t.ex. fffffda5), en vanlig sträng (t.ex. My String) eller ett reguljärt uttryck (t.ex. colou?r).</p></body></html>'}, 3334: {'other': 'Reguljärt uttryck'}, 3337: {'other': 'Ingen giltig söktyp har valts. Rapportera detta till utvecklarna.'}, 3342: {'other': 'Det är ingen giltig hexsträng.'}, 3344: {'other': 'Ingen giltig teckenuppsättning har valts. Rapportera detta till utvecklarna.'}, 3345: {'other': 'Inget giltigt sökområde har valts. Rapportera detta till utvecklarna.'}, 3348: {'other': 'Inget paket innehöll den strängen i sin infokolumn.'}, 3349: {'other': 'Inget paket innehöll den strängen i de avkodade paketdetaljerna.'}, 3350: {'other': 'Inget paket innehöll den strängen i sina konverterade data.'}, 3351: {'other': 'Inget paket matchade det filtret.'}, 3354: {'other': 'Sök i paket stöder endast sökning efter strängar och reguljära uttryck.'}}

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
(D/'batch-0067-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
