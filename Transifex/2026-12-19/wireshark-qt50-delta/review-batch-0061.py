import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0061-current.json').read_text())
fixes = {3006: {'other': '%1 stöder inte PCM vid %2. Det föredragna formatet är %3'}, 3014: {'other': 'Konfigurationsram'}, 3017: {'other': 'Nyttolaster'}, 3019: {'other': 'Starta uppspelning av alla strömmar som inte är tystade'}, 3020: {'other': 'Pausa/återuppta uppspelningen'}, 3021: {'other': 'Stoppa uppspelningen'}, 3022: {'other': 'Aktivera/inaktivera överhoppning av tystnad vid uppspelning'}, 3024: {'other': 'Minsta längd på tystnad som ska hoppas över, i sekunder'}, 3026: {'other': 'Samplingsfrekvens för ljudutmatning:'}, 3027: {'other': 'Jitterbuffert:'}, 3028: {'other': 'Den simulerade jitterbufferten i millisekunder.'}, 3029: {'other': 'Uppspelningens tidsstyrning:'}, 3030: {'other': '<strong>Jitterbuffert</strong>: Använd en jitterbuffert för att simulera RTP-strömmen så som slutanvändaren hörde den.\n<br/>\n<strong>RTP-tidsstämpel</strong>: Använd RTP-tidsstämpeln i stället för paketets ankomsttid. Detta återskapar inte RTP-strömmen så som användaren hörde den, men är användbart när RTP skickas genom en tunnel och de ursprungliga pakettiderna saknas.\n<br/>\n<strong>Oavbrutet läge</strong>: Ignorera RTP-tidsstämpeln. Spela upp strömmen i takt med att den blir klar. Detta är användbart när RTP-tidsstämpeln saknas.'}, 3031: {'other': 'Jitterbuffert'}, 3034: {'other': '<html><head/><body><p>Visa tidsstämplarna som klockslag (markerat) eller som sekunder sedan fångsten började (omarkerat).</p></body></html>'}, 3035: {'other': 'Klockslag'}, 3037: {'other': '<html><head/><body><p>Justera samplingsfrekvensen för vågformsvisningen. Högre värden visar övertoner med högre frekvens men kräver mer bearbetningstid. Värden mellan 1 kHz och 48 kHz stöds.</p></body></html>'}, 3040: {'other': 'Exportera ljudet från alla valda kanaler som inte är tystade eller nyttolasten från en kanal.'}, 3042: {'other': 'Spara ljuddata med början vid markören'}, 3044: {'other': 'Spara ljuddata synkroniserade med början av den tidigaste strömmen.'}, 3045: {'other': '&Filens synkroniserade ljud'}, 3046: {'other': 'Spara ljuddata synkroniserade med början av fångstfilen.'}, 3047: {'other': '&Nyttolast'}, 3048: {'other': 'Spara RTP-nyttolasten för den valda strömmen.'}}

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
(D/'batch-0061-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
