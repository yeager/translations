import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0046-current.json').read_text())
fixes = {2256: {'other': '<html><head/><body><p>Exportera ett namn och ett värde för varje fält</p></body></html>'}, 2258: {'other': '<html><head/><body><p>Exportera ett namn och ett värde för varje fält, med paketdata i hexadecimal form</p></body></html>'}, 2260: {'other': 'Gruppruta'}, 2262: {'other': '<html><head/><body><p>Rader med paketsammanfattningar som liknar dem i paketlistan</p></body></html>'}, 2263: {'other': 'Sammanfattningsrad'}, 2277: {'other': 'Inkludera tidsstämpel som förtext'}, 2276: {'other': '<html><head/><body><p>Skapa hexdumpar för sekundära datakällor, till exempel återassemblerade eller dekrypterade buffertar, utöver ramen</p></body></html>'}, 2278: {'other': '<html><head/><body><p>Inkludera varje rams tidsstämpel omedelbart före dess hexdump med det aktuella tidsvisningsformatet.</p></body></html>'}, 2280: {'other': 'Tagga länkar'}, 2284: {'other': '… som HTML'}, 2287: {'other': '[ Kommentaren överskrider %1. Avbryter. ]'}, 2296: {'other': 'Anpassa storleken efter innehållet'}, 2297: {'other': '<html>Värden visar de obearbetade värdena för fälten.<p>Strängar visar läsbara strängar i stället för obearbetade värden för fälten. Gäller endast anpassade kolumner med fält som har värdesträngar och anpassade kolumner som kan omvandlas till strängar.<p>Detaljer visar värdena med samma format som i vyn Paketdetaljer. Gäller endast anpassade kolumner.</html>'}}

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
(D/'batch-0046-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
