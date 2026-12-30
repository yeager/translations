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
'python3-aioecosmart':('Asynkron klient för Ecosmarts elpris-API',[
'Detta bibliotek hämtar grossistpriser på el i Nya Zeeland för de anslutningspunkter som är tillgängliga med en Ecosmart-kontos API-nyckel. Det stöder aktuella och historiska spotpriser med fem minuters intervall, WITS-prisprognoser och fastställda halvtimmespriser.',
'Det hämtar också uppgifter om anslutningspunkter, information om anropsgränser samt nästa dags billigaste och dyraste halvtimmar. API-svaren returneras som typade modeller med särskilda undantag för autentisering, anslutning, ogiltiga intervall och överskridna anropsgränser.']),
'python3-aioengiebelgium':('Inofficiell asynkron klient för ENGIE Belgiums kund-API',[
'Klienten hämtar kundkonton, energiavtal, leveranspunkter, mätaravläsningar, energianvändning och kostnader, fakturor, effekttoppar för kapacitetstariffer, tidsscheman för användning, prognoser för solelöverskott och EPEX-priser för nästa dag. Den ger också åtkomst till laddningsdata för elfordon, inställningar för Smart Charge, styrning av happy-hour-tjänster och hjälpfunktioner för att utvärdera regler för kostnader, happy hour och solelöverskott.',
'Autentiseringen stöder flerfaktorsverifiering via sms och e-post, automatisk förnyelse av åtkomsttoken och rotation av förnyelsetoken med återanrop för att spara nya tokenpar.']),
'python3-aiofarmad':('Klient för patientportalen Mijn Farmad Apotheek',[
'Mijn Farmad Apotheek är en ständigt tillgänglig webbportal och mobilapp för belgiska apotek som är anslutna till Farmad-plattformen. Detta bibliotek ger asynkron åtkomst till portalens kund-API.',
'Klienten autentiserar sig via den värdbaserade inloggningen, inklusive valfria engångskoder, och hanterar förnyelse av åtkomsttoken. Den hämtar konto- och patientuppgifter, apoteksuppgifter, läkemedelsscheman, servicemeddelanden och poster ur produktkatalogen.',
'Det går att läsa apotekskonversationer samt skapa och skicka meddelandeutkast med PDF-bilagor. Orderfunktionerna hanterar varukorgsutkast, skickar beställningar, begär avbokningar och startar onlinebetalningar när apoteket stöder det.']),
'python3-aiomodernforms':('Asynkron klient för Modern Forms-fläktar',[
'Detta paket gör det möjligt att styra och övervaka Modern Forms-fläktar programmatiskt. Det har främst skapats för att låta tredjepartsprogram automatisera fläktarnas beteende.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-aioraven':('Asynkron kommunikation med Rainforest RAVEn-enheter',[
'Detta paket tillhandahåller ett asynkront bibliotek för kommunikation med Rainforest RAVEn-enheter.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-aiospinel':('Asynkront bibliotek för Spinel-protokollet för OpenThread',[
'Detta bibliotek låter en värddator kommunicera med OpenThreads radiokoprocessorer via en seriell anslutning. Det skickar kommandon, matchar svar mot förfrågningar och stöder läsning, skrivning och övervakning av Spinel-egenskaper.',
'Det kan också fråga efter firmwareversionen, återställa koprocessorn och begära att den går in i sin starthanterare.']),
'python3-aiowebostv':('Bibliotek för styrning av LG-tv-apparater med webOS',[
'Detta paket tillhandahåller ett Python-bibliotek för att styra LG-tv-apparater med webOS.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-aiowithings':('Asynkron Python-klient för Withings',[
'Detta paket tillhandahåller en asynkron Python-klient för Withings. Withings tillhandahåller enheter som klockor, vågar med mera.',
'Detta paket är ett beroende för Home Assistant.']),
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
write_json(root/'DDTP-ranked-curated-044.json',rows)
print('Curated',len(rows))
