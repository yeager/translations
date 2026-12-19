import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0043-current.json').read_text())
fixes = {2105: {'other': 'Stil för huvudverktygsraden:'}, 2108: {'other': 'Ikoner och text'}, 2110: {'other': '<html><head/><body><p>Anpassad fönstertitel som läggs till efter den befintliga titeln<br/>%F = filsökväg till fångstfilen<br/>%P = profilnamn<br/>%S = en villkorligt avskiljningstecken (&quot; - &quot;) som bara visas när den omges av variabler med värden eller statisk text<br/>%V = versionsinformation</p></body></html>'}, 2112: {'other': '<html><head/><body><p>Anpassad fönstertitel som läggs till före den befintliga titeln<br/>%F = filsökväg till fångstfilen<br/>%P = profilnamn<br/>%S = en villkorligt avskiljningstecken (&quot; - &quot;) som bara visas när den omges av variabler med värden eller statisk text<br/>%V = versionsinformation</p></body></html>'}, 2114: {'other': 'Använd systeminställningen'}, 2120: {'other': '<html><head/><body><p>Lägg till ett rör att fånga från eller ta bort ett befintligt rör från listan.</p></body></html>'}, 2132: {'other': 'Den här versionen av Wireshark stöder inte fjärrgränssnitt.'}, 2135: {'other': 'Sök efter en MAC-adress eller ett adressprefix. Bitar för särskilda ändamål maskeras.'}, 2137: {'other': 'Sök efter tillverkarnamn med ett reguljärt uttryck som inte skiljer på stora och små bokstäver.'}, 2141: {'other': 'Markera alla'}}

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
(D/'batch-0043-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
