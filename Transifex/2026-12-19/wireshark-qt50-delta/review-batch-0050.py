import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0050-current.json').read_text())
fixes = {2453: {'other': 'Ram'}, 2457: {'other': 'Öppna inställningarna för %1 …'}, 2466: {'other': 'Markera det här alternativet för att bara visa ändrade inställningar.'}, 2473: {'other': 'Layout'}, 2486: {'other': 'Rubrik med fångstinformation'}, 2487: {'other': '<html><head/><body><p>Använd tangenterna &quot;+&quot; och &quot;-&quot; för att zooma in och ut i förhandsvisningen. Använd tangenten &quot;0&quot; för att återställa zoomnivån.</p></body></html>'}, 2492: {'other': 'Sid&inställningar …'}, 2495: {'other': 'Det gick inte att skriva ut till %1.'}, 2496: {'other': 'Skapa en ny profil med standardinställningarna.'}, 2500: {'other': 'Antalet paket eller händelser att kontrollera vid automatiskt profilbyte.'}}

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
(D/'batch-0050-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
