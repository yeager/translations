import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0074-current.json').read_text())
fixes = {3653: {'other': 'Det går inte att välja intervallet.'}, 3663: {'other': 'Kör ett program med miljövariabeln SSLKEYLOGFILE satt till den fil som anges i inställningen för TLS-nyckelloggens filnamn. Det gör att Wireshark kan dekryptera TLS. Ange nyckelloggfilen och starta fångsten innan du startar programmet så att de första TLS-handskakningarna fångas.'}, 3664: {'other': '<span style=" font-size:small;">Firefox och Chrome är kända för att fungera. Om webbläsaren du vill använda redan körs måste du stänga den innan du startar den härifrån. Kommandoradsalternativ stöds.</span>'}, 3665: {'other': 'Sökväg till loggfilen för TLS huvudhemlighet och förhuvudhemlighet (tls.keylog_file)'}, 3666: {'other': '<span style=" font-size:small;">TLS-sessionernas hemligheter loggas i den här filen. Om du ändrar fältet klickar du på Spara för att uppdatera TLS-inställningarna.</span>'}, 3675: {'other': 'Ctrl+Skift+Klick'}, 3676: {'other': 'Klick'}, 3697: {'other': 'Skift+Kommando+Klick'}, 3699: {'other': 'Välj en fil och lägg till dess regler sist i listan.'}}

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
(D/'batch-0074-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
