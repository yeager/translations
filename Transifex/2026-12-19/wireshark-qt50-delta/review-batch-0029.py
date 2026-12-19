import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0029-current.json').read_text())
fixes = {
1401: {'other': 'Om filen innehåller information som anger om paketet är inkommande eller utgående.'},
1404: {'other': 'Riktningsmarkering:'},
1408: {'other': 'Namnet på gränssnittet som ska anges i den importerade fångstfilen'},
1409: {'other': 'Falskt gränssnitt, import från hexdump'},
1412: {'other': 'Textfilen saknar förskjutningsvärden'},
1414: {'other': '<html><head/><body><p>Om flera bytegrupper ska tolkas med omvänd byteordning (little-endian) i stället för nätverkets standardordning (big-endian).</p></body></html>'},
1415: {'other': '<html><head/><body><p>Ett Perl-kompatibelt reguljärt uttryck som fångar ett enskilt paket i filen med namngivna grupper som identifierar data som ska importeras. Ankaren ^ och $ matchar även före respektive efter radbrytningar </p><p>Den enda obligatoriska gruppen är data, men även time, dir och seqno stöds.</p><p>Flaggor för reguljära uttryck: DUPNAMES, MULTILINE och NOEMPTY</p></body></html>'},
1416: {'other': '<small><i>rekommenderat reguljärt uttryck:</small></i>'},
1417: {'other': 'Formatet som används för att tolka tidsstämplar i textfilen (t.ex. %H:%M:%S.). Formatspecifikationerna baseras på strptime(3)'},
1418: {'other': '<html><head/><body><p>Formatet som används för att tolka tidsstämplar i textfilen (t.ex. %H:%M:%S.%f).</p><p>Formatspecifikationerna baseras på strptime(3), med tillägget %f för bråkdelar av sekunder. Precisionen hos %f beror på hur många siffror formatkoden innehåller.</p></body></html>'},
1419: {'other': '%H:%M:%S.%f'},
1420: {'other': 'Exempel på tidsstämpel'},
1421: {'other': 'Inkapslingstyp:'},
1422: {'other': 'Inkapslingstypen för ramarna i den importerade fångstfilen'},
1423: {'other': 'Lägg till ett Ethernet-huvud och ett IP-huvud före varje ram'},
1425: {'other': 'Lägg till ett Ethernet-huvud, ett IP-huvud och ett UDP-huvud före varje ram'},
1426: {'other': 'Lägg till ett Ethernet-huvud, ett IP-huvud och ett TCP-huvud före varje ram'},
1427: {'other': 'Lägg till ett Ethernet-huvud, ett IP-huvud och ett SCTP-huvud före varje ram'},
1428: {'other': 'Lägg till ett Ethernet-huvud, ett IP-huvud och ett SCTP-huvud (DATA) före varje ram'},
1431: {'other': 'Protokollavkodare'},
1432: {'other': 'IP-protokoll-ID för varje ram'},
1433: {'other': 'IP-källadressen i varje ram'},
1434: {'other': 'IP-destinationsadressen i varje ram'},
1435: {'other': 'Källporten för UDP, TCP eller SCTP i varje ram'},
1436: {'other': 'Protokollidentifieraren för SCTP DATA-nyttolasten i varje ram'},
1437: {'other': 'Destinationsporten för UDP, TCP eller SCTP i varje ram'},
1438: {'other': 'Lägg till ett Ethernet-huvud före varje ram'},
1443: {'other': 'Lämna ramarna oförändrade'},
1444: {'other': 'Inget extra huvud'},
1447: {'other': 'Källport:'},
1448: {'other': 'EtherType-värdet för varje ram'},
1450: {'other': 'Verifieringstaggen för SCTP i varje ram'},
}
T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; review = []; writes = 0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r = s.get(base + 'resource_strings/' + sid, timeout=45); r.raise_for_status()
 src = r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f'Source changed at row {row["order"]}')
 before = row['target']; wanted = fixes.get(row['order'], before)
 if wanted != before:
  r = s.patch(base + 'resource_translations/' + tid, json={'data': {'type': 'resource_translations', 'id': tid, 'attributes': {'strings': wanted}}}, timeout=60); r.raise_for_status(); writes += 1
 r = s.get(base + 'resource_translations/' + tid, timeout=45); r.raise_for_status()
 target = r.json()['data']['attributes'].get('strings') or {}
 if target != wanted: raise RuntimeError(f'Readback mismatch at row {row["order"]}')
 review.append({**row, 'before': before, 'target': target, 'changed': before != target, 'reviewed': True, 'transifex_reviewed_flag': False})
 print('verified', row['order'], flush=True)
(D / 'batch-0029-reviewed.json').write_text(json.dumps(review, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'reviewed': len(review), 'corrected': sum(r['changed'] for r in review), 'api_writes_verified': writes, 'review_flags_set': 0}, ensure_ascii=False))
