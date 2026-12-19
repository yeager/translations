import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0039-current.json').read_text())
fixes = {1903: {'other': 'Saknade i UL'}, 1909: {'other': 'Saknade i DL'}, 1910: {'other': 'LTE RLC-statistik (%1 UE:er, %2 ramar)'}, 1922: {'other': 'Stega in (F11)'}, 1931: {'other': 'Från: yttre variabler'}, 1941: {'other': 'Välj en rad för att granska lokala och yttre variabler i den stackramen. Dubbelklicka på en Lua-stackram för att öppna dess plats i källkoden.'}, 1934: {'other': '<p><b>Lokala variabler</b><br/>Parametrar och lokala variabler för den valda stackramen.</p><p><b>Yttre variabler</b><br/>Yttre variabler som funktionen faktiskt använder från omgivande kod. Variabler som funktionen inte refererar till visas inte här.</p><p><b>Globala variabler</b><br/>Namn från tabellen för den globala miljön.</p><p>Värden som skiljer sig från föregående paus visas med <b>fet stil i accentfärg</b> och blinkar kort när ändringen upptäcks vid en paus.</p>'}, 1943: {'other': '<p><b>Uttryck</b><br/>Pausa endast när detta Lua-uttryck är sant i den aktuella ramen. Körningsfel räknas som falska och visas som en varningsikon på raden.</p><p><b>Träffantal</b><br/>Styr pausen med en träffräknare. Listan bredvid <i>N</i> väljer jämförelseläge: <code>from</code> pausar vid varje träff från <i>N</i> och framåt (standard); <code>every</code> pausar vid träffarna <i>N</i>, 2&times;<i>N</i>, 3&times;<i>N</i>, &hellip;; <code>once</code> pausar vid den <i>N</i>:e träffen och inaktiverar brytpunkten. Räknaren bevaras vid redigering; högerklicka på raden för att återställa den.</p><p><b>Loggmeddelande</b><br/>Skriv en rad till utdata för <i>Evaluate</i> (och Wiresharks felsökningslogg) varje gång brytpunkten träffas &mdash; efter att villkoren för <i>Träffantal</i> och eventuella <i>Uttryck</i> är uppfyllda. Som standard fortsätter körningen; klicka på pausreglaget på redigeringsraden för att också pausa efter utskrift. Taggar: <code>{expr}</code> (valfritt Lua-värde); <code>{filename}</code>, <code>{basename}</code>, <code>{line}</code>, <code>{function}</code>, <code>{what}</code>; <code>{hits}</code>, <code>{depth}</code>, <code>{thread}</code>; <code>{timestamp}</code>, <code>{datetime}</code>, <code>{epoch}</code>, <code>{epoch_ms}</code>, <code>{elapsed}</code>, <code>{delta}</code>; <code>{{</code> / <code>}}</code> för bokstavliga klammerparenteser.</p><p>Redigera cellen <i>Plats</i> (dubbelklicka, F2 eller högerklicka &rarr; Redigera) för att lägga till en av dessa. En vit kärna inuti brytpunktsmarkeringen &mdash; i listan och i marginalen &mdash; markerar rader som har tillägg.</p>'}}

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
(D/'batch-0039-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
