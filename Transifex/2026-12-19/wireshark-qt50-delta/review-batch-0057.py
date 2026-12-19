import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0057-current.json').read_text())
fixes = {2828: {'other': 'Villkoret gav ett fel vid senaste utvärderingen. Felet behandlas som falskt utan meddelande. Redigera eller återställ brytpunkten för att rensa felet.'}, 2847: {'other': 'Utan autentisering'}, 2811: {'other': '<p><b>Sammanfattning av träffantal</b></p><p><code>≥N</code> &mdash; läget <i>från</i>: pausa från träff <i>N</i> och framåt.<br/><code>×N</code> &mdash; läget <i>varje</i>: pausa vid träffarna <i>N</i>, <i>2N</i>, <i>3N</i>, &hellip;<br/><code>@N</code> &mdash; läget <i>en gång</i>: pausa en gång vid den <i>N</i>:e träffen och inaktivera sedan.</p><p>Cellen börjar med den löpande träffräknaren; om en spärr är inställd följer den inom parenteser, t.ex. <code>3 (≥10)</code>. Utan träffspärr innehåller cellen bara räknaren.</p><p>Redigera cellen <i>Plats</i> för att ange eller ändra spärren (se avsnittet om brytpunktstillägg).</p>'}}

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
(D/'batch-0057-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
