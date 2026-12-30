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
'python3-bond-async':('Asynkront omslagsbibliotek för Bond Local API',[
'Detta paket tillhandahåller ett asynkront Python-omslagsbibliotek för Bond Local API.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-bring-api':('Inofficiellt paket för Bring!-API:et för inköpslistor',[
'Detta paket tillhandahåller ett inofficiellt Python-paket för åtkomst till Bring!-API:et för inköpslistor.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-brutils':('Lös vardagsproblem vid utveckling av brasilianska företagsprogram',[
'Ett antal bibliotek för de uppgifter som brasilianska system hanterar, såsom CPF, CNPJ, CEP, registreringsskyltar, telefonnummer och betalningsavier (boletos). De validerar, formaterar, tolkar och genererar dessa uppgifter.']),
'python3-bzrformats':('Format för versionshantering i Bazaar',[
'bzrformats ger stöd för Bazaars versionshanteringsformat. Det innehåller implementationer för att läsa och skriva Bazaar-arkivformat, däribland knit, pack och groupcompress.',
'Detta paket innehåller biblioteket för Python 3.']),
'python3-ceilometermiddleware':('OpenStack Telemetry-mellanvara för att generera mätvärden – Python 3.x',[
'Detta paket tillhandahåller mellanvarumoduler som är utformade för att generera händelse- och mätdata som Ceilometer kan använda.',
'Detta paket innehåller modulen för Python 3.x.']),
'python3-censys-doc':('Lättanvänt och lättviktigt omslag för Censys API:er (gemensam dokumentation)',[
'Python 3.9 och senare stöds för närvarande. Biblioteket har testats med Python 3.9 och 3.x (för närvarande version 3.13).',
'Detta är det gemensamma dokumentationspaketet.']),
'python3-certbot-dns-netcup':('Certbot-insticksmodul för DNS-autentisering via netcup (Python 3)',[
'Detta Certbot-tillägg automatiserar slutförandet av en dns-01-utmaning genom att skapa och ta bort TXT-poster med hjälp av netcups API.',
'Detta paket innehåller Python 3-biblioteket.']),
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
write_json(root/'DDTP-ranked-curated-047.json',rows)
print('Curated',len(rows))
