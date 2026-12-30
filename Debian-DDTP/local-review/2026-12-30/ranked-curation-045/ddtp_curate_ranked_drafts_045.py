#!/usr/bin/env python3
"""Source-compared Swedish drafts from the live-preflight candidate list."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'python3-airtouch4pyapi':('API för temperaturstyrning med Airtouch 4',[
'Detta paket tillhandahåller en klient för det API som lokalt via TCP gör det möjligt att styra en Airtouch 4-regulators klimatanläggning, inklusive temperatur, på/av-läge och driftläge.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-airtouch5py':('Klient för Airtouch 5',[
'Detta paket tillhandahåller en klient för Airtouch 5.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-aodh':('OpenStack Telemetry (Ceilometer) Alarming – Python-bibliotek',[
'Ceilometer syftar till att erbjuda faktureringssystem en enda kontaktpunkt med alla räknare som behövs för att fastställa kundfaktureringen, för alla nuvarande och framtida OpenStack-komponenter. Leveransen av räknare måste vara spårbar och möjlig att granska, räknarna måste enkelt kunna utökas för nya projekt och agenter som samlar in data bör vara oberoende av det övergripande systemet.',
'(En ceilometer är ett instrument som mäter molntäcket.)',
'Detta paket innehåller de Python-bibliotek som behövs för alla delar av Aodh.']),
'python3-arcam-fmj':('Kommunikation med Arcam-mottagare',[
'Detta paket tillhandahåller ett Python-bibliotek för kommunikation med Arcam-mottagare.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-barbican':('OpenStack Key Management Service – Python-filer',[
'Barbican-projektet tillhandahåller tjänster för säker lagring, tillhandahållande och hantering av känsliga hemliga klientuppgifter, såsom krypteringsnycklar. Det syftar till att vara användbart i alla miljöer, även stora tillfälliga moln.',
'Detta paket innehåller Python-filerna och biblioteken.']),
'python3-blazar':('Resursreservationstjänst för OpenStack – Python-filer',[
'Blazar är en tjänst för resursreservation i OpenStack. Blazar gör det möjligt för användare att reservera en viss typ och mängd resurser under en viss tidsperiod och hyr ut dessa resurser till användarna utifrån deras reservationer.',
'Detta paket innehåller Python-biblioteken.']),
'python3-blazar-dashboard':('Horizon-insticksmodul för Blazar Reservation Service i OpenStack',[
'Blazar är en tjänst för resursreservation i OpenStack. Blazar gör det möjligt för användare att reservera en viss typ och mängd resurser under en viss tidsperiod och hyr ut dessa resurser till användarna utifrån deras reservationer.',
'Detta paket innehåller OpenStack-panelen.']),
}

rows=[]
for r in map(json.loads,(root/'DDTP-popcon-fallback-072-live-preflight.jsonl').read_text().splitlines()):
 n=r['package']
 if n not in T or any(r['source_sha256']==p['source_sha256'] and n==p['package'] for p in rows):continue
 short,paras=T[n]
 long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',advisory_only=True,review_note='Compared source meaning, identifiers and paragraph structure with the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
assert len(rows)==len(T)
write_json(root/'DDTP-ranked-curated-045.json',rows)
print('Curated',len(rows))
