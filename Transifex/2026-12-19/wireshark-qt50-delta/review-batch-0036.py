import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0036-current.json').read_text())
fixes = {1754: {'other': 'Det gick inte att ansluta LBM-strömmen till uttaget'}, 1761: {'other': 'Ingen'}, 1765: {'other': 'Visa kolumnens definition i kolumnens snabbmeny'}, 1768: {'other': '<html><head/><body><p>Om fler än så här många rader visas inaktiveras sortering efter kolumner som kräver avkodning av paket. Ett högre värde ökar minnesförbrukningen eftersom fler kolumnvärden cachas.</p></body></html>'}, 1769: {'other': 'Aktivera färgläggning när pekaren hålls över ett paket'}, 1772: {'other': 'Färgvisningsläge för paketlistan:'}, 1776: {'other': 'Lika breda ränder'}, 1790: {'other': '<h2>Dokumentation</h2>'}, 1791: {'other': 'Dokumentation'}, 1792: {'other': 'Öppnar Wiresharks webbplats med dokumentation'}, 1796: {'other': 'Flytta upp'}, 1797: {'other': 'Flytta ned'}}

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
(D/'batch-0036-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
