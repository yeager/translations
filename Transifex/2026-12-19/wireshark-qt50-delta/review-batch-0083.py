import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0083-current.json').read_text())
fixes = {4110: {'other': 'Ram runt textfält. Automatiskt värde: palette.mid, justerad så att den syns mot palette.base.'}, 4113: {'other': 'Förskjut alla paket med'}, 4120: {'other': 'Ångra alla förskjutningar'}, 4122: {'other': 'Paketnummer måste vara mellan 1 och %1.'}, 4124: {'other': 'Tidsförskjutning är inte tillgänglig medan paket fångas.'}, 4126: {'other': 'Kunde inte öppna basfilen %1 för läsning: %2'}, 4128: {'other': 'Kan inte skapa en tillfällig fil'}, 4129: {'other': '<html><head/><body><p>Visa uppslagna adresser och portnamn i stället för enbart värden. Motsvarande inställning för namnuppslagning måste vara aktiverad.</p></body></html>'}, 4131: {'other': '<html><head/><body><p>Visa exakta tal i stället för avrundade tal med SI-prefix. (Vid sortering används alltid exakta tal.)</p></body></html>'}, 4137: {'other': '<html><head/><body><p>Visa absoluta tider i starttidskolumnen.</p></body></html>'}, 4142: {'other': 'Anpassa alla kolumners bredd efter innehållet'}}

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
(D/'batch-0083-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
