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
'python3-chemps2':('Python 3-gränssnitt till libchemps2-3t64',[
'chemps2 är ett vetenskapligt bibliotek med en spinnanpassad implementation av densitetsmatrisrenormaliseringsgruppen (DMRG) för ab initio-kemisk beräkning. Med denna vågfunktionsmetod går det att nå numerisk noggrannhet i aktiva rum som ligger utanför räckvidden för fullständig konfigurationsinteraktion (FCI), och att extrahera de reducerade densitetsmatriserna för två, tre och fyra partiklar (2-, 3- och 4-RDM) för det aktiva rummet.',
'För allmänna aktiva rum med upp till 40 elektroner i 40 orbitaler kan DMRG användas, och för endimensionella aktiva rum upp till 100 elektroner i 100 orbitaler. Det går också lätt att extrahera 2-RDM för dessa aktiva rum, medan 3- och 4-RDM är begränsade till omkring 28 orbitaler.',
'När det aktiva rummet blir för beräkningskrävande för FCI kan DMRG ersätta FCI-lösaren i metoden för självkonsekvent fält i det fullständiga aktiva rummet (CASSCF) och i motsvarande störningsteori av andra ordningen (CASPT2). Metoderna kallas då DMRG-SCF respektive DMRG-CASPT2. För DMRG-SCF krävs 2-RDM för det aktiva rummet och för DMRG-CASPT2 krävs 4-RDM.',
'Detta paket installerar biblioteket för Python 3.']),
'python3-cherrypy-foundation-doc':('Dokumentation för cherrypy-foundation',[
'Detta paket innehåller HTML-dokumentationen för cherrypy-foundation.']),
'python3-cloudkitty':('OpenStack Rating as a Service – Python-bibliotek',[
'CloudKitty syftar till att överbrygga klyftan mellan system för insamling av mätvärden, som ceilometer, och ett faktureringssystem.',
'Alla mätvärden samlas in, aggregeras och bearbetas av olika prisberäkningsmoduler. Därefter kan du fråga CloudKittys lagring efter bearbetade data och enkelt skapa rapporter.',
'De flesta delar av CloudKitty är modulära så att du enkelt kan utöka baskoden för ditt eget användningsfall.',
'Detta paket innehåller Python-biblioteken.']),
'python3-coards':('Tolk för tider enligt COARDS (Python 3)',[
'Denna modul är avsedd att hjälpa till att tolka tidsvärden som återges enligt COARDS-konventionen.',
'Vad är COARDS?',
'The Cooperative Ocean-Atmosphere Research Data Service (COARDS) är ett gemensamt projekt mellan NOAA-laboratorier och universitet. Det är ett webbaserat system för att hitta och hämta viktiga klimatdatauppsättningar och visualisera valda delar med direktåtkomst. Forskare vid de deltagande institutionerna och på andra håll kan snabbt få tillgång till oceanografiska och atmosfäriska datauppsättningar. COARDS är ett verkligt "virtuellt datacenter" där användare kan hämta data från valfri deltagande plats utan att behöva veta var de faktiskt finns.',
'Detta paket tillhandahåller biblioteket för Python 3.']),
'python3-compressed-tensors':('Utökar safetensors-filer med komprimerade tensordatatyper',[
'Biblioteket compressed-tensors utökar safetensors-formatet och ger ett flexibelt och effektivt sätt att lagra och hantera komprimerade tensordata. Biblioteket stöder olika kvantiserings- och gleshetsscheman, vilket gör det till ett enhetligt format för att hantera olika modelloptimeringar som GPTQ, AWQ, SmoothQuant, INT8, FP8, SparseGPT och fler.']),
'python3-crownstone-cloud':('Hämta data från molnet och slå om Crownstone-enheter',[
'Detta paket tillhandahåller ett asynkront Python-bibliotek för att hämta data från molnet och slå om Crownstone-enheter. Funktioner:\n  * Asynkront: använder asyncio och aiohttp och är optimerat för hastighet.\n  * Lättanvänt: synkronisera alla dina Crownstone Cloud-data med ett enda kommando!\n  * Strukturerat: hitta enkelt dina data!\n  * Komplett: ställ in strömläge och ljusstyrka för dina Crownstone-enheter på distans!\n  * Flexibelt: logga in och hämta data för flera konton samtidigt!',
'Detta paket är ett beroende för Home Assistant.']),
'python3-crownstone-core':('Gemensamma definitioner och verktyg för Crownstone-integrationer',[
'Crownstone är ett system för smarta byggnader och positionering inomhus som bygger på Bluetooth Low Energy-enheter installerade som adaptrar eller inbyggda bakom eluttag och i armaturer. Enheterna kan slå på och dimra ansluten utrustning, mäta effektförbrukning och ge information om närvaro och position på rumsnivå.',
'Detta bibliotek innehåller gemensamma klasser, konstanter, datadefinitioner, undantag och verktygskod som används av Crownstones Python-komponenter.',
'Det tillhandahåller den gemensamma terminologi som de separata paketen för Crownstone BLE, UART, molnet och serverförmedlade händelser använder vid hantering av data för Crownstone-enheter och relaterade tjänster. Definitionerna täcker gemensamma begrepp som enhetsidentifierare, delade värdetyper, protokollrelaterade strukturer och felhantering.']),
'python3-crysfml':('Biblioteket Crystallographic Fortran Modules – Python-bindningar',[
'Biblioteket Crystallographic Fortran Modules (CrysFML) är en uppsättning moduler med procedurer av intresse för kristallografiska tillämpningar.',
'Detta paket innehåller bindningarna till Python-biblioteket.']),
}

rows=[]
for r in map(json.loads,(root/'DDTP-popcon-fallback-072-live-preflight.jsonl').read_text().splitlines()):
 n=r['package']
 if n not in T or any(r['source_sha256']==p['source_sha256'] and n==p['package'] for p in rows):continue
 short,paras=T[n]
 long='\n .\n'.join('\n'.join(textwrap.fill(line,75,initial_indent=' ' if not line.startswith(' - ') else ' - ',subsequent_indent='   ' if line.startswith(' - ') else ' ',break_on_hyphens=False) for line in p.splitlines()) for p in paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',advisory_only=True,review_note='Compared source meaning, identifiers and paragraph structure with the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
assert len(rows)==len(T)
write_json(root/'DDTP-ranked-curated-050.json',rows)
print('Curated',len(rows))
