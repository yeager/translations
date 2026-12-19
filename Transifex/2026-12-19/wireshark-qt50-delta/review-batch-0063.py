import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0063-current.json').read_text())
fixes = {3103: {'other': 'Ljuddirigering'}, 3104: {'other': '&Spela upp strömmar'}, 3106: {'other': '&Ange spellistan'}, 3109: {'other': 'Lägg till en ny uppsättning i den befintliga spellistan i RTP-spelaren'}, 3113: {'other': 'Avkodar strömmar …'}, 3114: {'other': 'Utanför sekvensordning'}, 3115: {'other': 'Jitterrelaterade bortfall'}, 3116: {'other': 'Felaktiga tidsstämplar'}, 3118: {'other': 'Dubbelklicka på en cell för att ändra ljuddirigeringen'}, 3122: {'other': ', start: %1. Dubbelklicka på grafen för att ange var uppspelningen ska börja.'}, 3123: {'other': ', start: %1, markör: %2. Tryck på ”G” för att gå till paket %3. Dubbelklicka på grafen för att ange var uppspelningen ska börja.'}, 3130: {'other': 'Spara ljud'}, 3131: {'other': 'Rådata (*.raw)'}, 3132: {'other': 'Spara nyttolasten'}, 3134: {'other': 'Ingen ström har valts eller så innehåller ingen av de valda strömmarna ljud'}, 3136: {'other': 'Alla valda strömmar måste ha samma uppspelningsfrekvens. Det kan hjälpa att ställa in ljudutmatningens frekvens manuellt.'}, 3137: {'other': 'Inga strömmar kan sparas'}, 3138: {'other': 'Det går inte att skriva AU-filens huvud'}, 3139: {'other': 'Det går inte att skriva WAV-filens huvud'}, 3140: {'other': 'Nyttolasten kan bara sparas för en ljudström åt gången.'}, 3141: {'other': 'Dubbelklicka för att ändra ljuddirigeringen'}}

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
(D/'batch-0063-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
