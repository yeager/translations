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
'python-sphinxcontrib-video-doc':('Sphinx-tillägg för inbäddning av .mp4-, .webm- och .ogg-video (dokumentation)',[
'Detta paket låter dig bädda in videotyperna som definieras i HTML5-standarden i din Sphinx-baserade dokumentation. Det fungerar som ett omslag runt taggen <video>.',
'Detta paket innehåller dokumentationen för python3-sphinxcontrib-video.']),
'python-sphinxcontrib-youtube-doc':('Sphinx-tillägg för inbäddning av YouTube och Vimeo (dokumentation)',[
'Detta paket innehåller Sphinx-tillägget youtube. Tillägget definierar direktiven "youtube" och "vimeo" för att bädda in videor från YouTube, Vimeo och Peertube.',
'Detta paket innehåller dokumentationen för python3-sphinxcontrib-youtube.']),
'python-sphinxcontrib.datatemplates-doc':('Sphinx-tillägget "datatemplates" (dokumentation)',[
'Detta paket innehåller sphinxcontrb.datatemplates, ett tillägg för Sphinx som återger delar av reStructuredText-sidor från datafiler i format som JSON, YAML och CSV.',
'Detta är dokumentationspaketet.']),
'python3-agent-py':('Omslag kring iSpy Agent REST API',[
'Detta paket tillhandahåller ett omslag kring ett Python-omslag för ispyconnect.com-API:et. iSpy är programvara för videoövervakning.',
'Detta paket är ett beroende för Home Assistant.']),
'python3-aio-dvla-vehicle-enquiry':('Asynkron klient för Storbritanniens DVLA Vehicle Enquiry Service',[
'Detta bibliotek slår upp fordonsuppgifter utifrån registreringsnummer. Det skickar HTTPS-förfrågningar som autentiseras med en DVLA API-nyckel och returnerar det avkodade JSON-svaret. Det rapporterar autentiseringsfel, överskridna hastighetsgränser och ogiltiga registreringsnummer via separata undantag.']),
'python3-aioabrp':('Asynkron klient för A Better Routeplanner (ABRP)',[
'Detta bibliotek använder Iternios telemetri-API för att lista ägda och delade elfordon på ett ABRP-konto. Det hämtar också fordonskatalogen och modelluppgifter.',
'Det kan hämta ett fordons aktuella telemetri, skicka mätvärden och prenumerera på direkta uppdateringar för valda fordon via serverstyrda händelser. Uppdateringarna kan innehålla batteriets laddningsnivå, laddningsstatus och position. Biblioteket återansluter automatiskt efter tillfälliga anslutningsfel.']),
'python3-aioaxlevpp':('Asynkron klient för Axle Energys näthändelser',[
'Detta skrivskyddade bibliotek autentiserar sig mot Axle Energys Home Assistant-API med en token. När en händelse finns rapporterar det start- och sluttid, senaste uppdatering och om händelsen gäller import av el från nätet eller export till nätet. Det rapporterar också flaggan för att avstå när API:et tillhandahåller den.']),
'python3-aiobambulab':('Asynkron klient för Bambu Lab 3D-skrivare',[
'Detta bibliotek hittar skrivare på det lokala nätverket och kommunicerar med dem via MQTT med skrivarens LAN-åtkomstkod. Det tar emot uppdateringar om utskriftsförlopp, temperaturer, fel och filament i Automatic Material System (AMS).',
'Det kan pausa, återuppta eller stoppa en utskrift och justera temperaturer, fläkthastigheter och kammarbelysningen. Beroende på skrivarmodellen kan det hämta JPEG-bilder eller tillhandahålla URL:en till kamerans RTSPS-ström.']),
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
write_json(root/'DDTP-ranked-curated-043.json',rows)
print('Curated',len(rows))
