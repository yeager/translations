import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0069-current.json').read_text())
fixes = {3431: {'other': 'Inmatningsfält för visningsfilter'}, 3436: {'other': 'Visa paketets byte'}, 3454: {'other': 'ASCII och styrtecken'}, 3455: {'other': 'C-matris'}, 3461: {'other': 'Rust-matris'}, 3463: {'other': 'UTF-8 med specialtecken återgivna'}, 3469: {'other': 'Spara valda byte i paketet som …'}, 3473: {'other': 'Sök med reguljärt uttryck:'}, 3474: {'other': '<html>Musval av byte är aktiverat när<p>”Avkoda som” = Ingen<p>OCH<p>”Visa som” = ASCII, ASCII och styrtecken, EBCDIC eller Rådata</html>'}, 3477: {'other': 'Initierar protokollavkodare'}, 3478: {'other': 'Initierar uttagslyssnare'}, 3479: {'other': 'Initierar externa insticksmoduler för paketfångst'}, 3480: {'other': 'Registrerar protokollavkodare'}, 3482: {'other': 'Överlämnar protokollavkodare'}, 3490: {'other': 'Spara statistik som …'}, 3494: {'other': 'Konfigurationen hittades inte'}}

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
(D/'batch-0069-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
