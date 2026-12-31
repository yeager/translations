import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
source = json.loads((root.parent / 'DDTP-review-workbench-local-072.json').read_text())
reviews = {'python3-pynx584': ('Gränssnittsbibliotek och server för NX584-larmpaneler', ['Biblioteket kommunicerar med NetworX-larmpaneler via gränssnittsmodulen NX584. Det stöder både ASCII- och binära protokoll för hemautomation och underlättar kommunikation med olika larmpaneler, till exempel modellerna NX4/6/8/8E. Det är utformat för att styra och övervaka larmsystem genom anslutning till en värdenhet via en lokal seriell port eller en Serial-over-LAN-enhet. Användare kan bland annat hämta uppgifter om larmzoner och status, uppdatera zonstatus och begära systemstatus.']), 'python3-pyrisco': ('Bibliotek för kommunikation med Risco-larmsystem', ['Biblioteket kommunicerar med Risco-larmsystem via molnet eller lokala anslutningar. Via Risco Cloud hämtar det larmets tillstånd, till exempel områden, zoner och händelser. Det stöder aktivering och avaktivering samt partiell aktivering eller gruppaktivering av områden. En lokal anslutning kräver ingen molntjänst och ger omedelbara uppdateringar men kräver avancerad konfiguration, vid behov med åtkomst till systemcentralens kod och konfiguration av en proxy. Biblioteket skapar olika händelse- och statussensorer, till exempel för larm och fel, som återspeglar systemets aktuella tillstånd och senaste ändringar.']), 'python3-pytedee-async': ('Tedee-låsens klientpaket för asynkrona operationer', ['Biblioteket ger ett asynkront gränssnitt för kommunikation med Tedees smartlås. Användare kan kommunicera med låsen via Tedee Bridge och använda funktioner för att styra låsen, övervaka batteristatus och konfigurera låsinställningar. Biblioteket kommunicerar med låssystemets lokala komponenter via HTTP och möjliggör uppdateringar i realtid och fjärrstyrning av låsfunktionerna. Det är utformat för effektiv asynkron drift och underlättar kommunikation med och hantering av Tedees smartlås i ett nätverk.']), 'python3-starline': ('Bibliotek för kommunikation med StarLine-säkerhetssystem', ['Detta inofficiella Python-bibliotek kommunicerar med StarLine-säkerhetssystem via deras API. Det kan hämta fordonsdata som position, låsstatus och sensorvärden direkt från StarLine-portalen. Användare kan hantera och övervaka fordonens säkerhetsfunktioner och bland annat följa larm, motorstatus och miljöförhållanden i bilen.']), 'python3-surepy': ('Bibliotek för kommunikation med Sure Petcare API', ['Biblioteket kommunicerar med Sure Petcare API, som gör det möjligt att styra enheter som Sure Petcare Pet Door och Cat Flap Connect. Det kan låsa och låsa upp husdjursluckor, hämta position och status för husdjur och enheter samt ge tillgång till historiska data och tidigare aviseringar. Biblioteket kommunicerar med Sure Petcares molntjänster för att hantera och övervaka enheter för husdjur.']), 'python3-tessie-api': ('Bibliotek för kommunikation med Tessie API', ['Biblioteket kommunicerar med Tessie API för att hämta information om och styra olika funktioner i Tesla-fordon. Det stöder hämtning av fordonsdata, hantering av klimatinställningar, låsning och upplåsning av dörrar samt övervakning av laddningsstatus. Biblioteket kan skicka kommandon för att väcka bilen och styra fönstren samt hämta data från mediaspelaren. Användare kan också övervaka fordonets position och däcktryck. Kommunikationen underlättar underhåll och drift av Tesla-fordon via automatiserade skript och integrationer.']), 'python3-vsure': ('Läs och ändra status för Verisure-enheter via Mina sidor', ['Paketet tillhandahåller en Python 3-modul för att läsa och ändra status för Verisure-enheter via Verisure-appens API.', 'Programvaran har ingen koppling till Verisure Holding AB och utvecklarna tar inget juridiskt ansvar för funktionen eller säkerheten hos dina Verisure-larm och enheter.', 'Paketet är ett beroende för Home Assistant.']), 'python3-zwave-me-ws': ('WebSocket-bibliotek för Z-Wave.Me Z-Way-styrenheter', ['Biblioteket ger en WebSocket-anslutning för kommunikation med Z-Wave.Me Z-Way-styrenheter. Användare kan hantera Z-Way-enheter, däribland Z-Wave-, Zigbee-, EnOcean- och HTTP-baserade enheter. Biblioteket underlättar skapande och uppdatering av enheter samt hantering av nya enheter med specifika användardefinierade funktioner. Det hjälper till att hämta enhetsuppgifter, skicka kommandon till enheter och hantera WebSocket-anslutningen. Det är utformat för Z-Way-ekosystemet och ger effektiv kommunikation och styrning av enheter för smarta hem.'])}
rows = []
def wrap_paragraph(p):
    lines = []
    for line in p.splitlines():
        if line.startswith(' * '):
            lines.append(textwrap.fill(line[3:], 79, initial_indent='  * ', subsequent_indent='    ',
                                       break_long_words=False, break_on_hyphens=False))
        else:
            lines.append(textwrap.fill(line, 79, initial_indent=' ', subsequent_indent=' ',
                                       break_long_words=False, break_on_hyphens=False))
    return '\n'.join(lines)
for name, (short, paragraphs) in reviews.items():
    meta = next(r for r in source if r['package'] == name)
    assert sha(meta['original_short'], meta['original_long']) == meta['source_sha256']
    row = {k: meta[k] for k in ('package', 'description_id', 'description_md5', 'popcon_rank',
                                'original_short', 'original_long', 'source_sha256')}
    row.update(candidate_short=short, candidate_long=(chr(10)+" ."+chr(10)).join(map(wrap_paragraph, paragraphs)),
               language_checked=True, live_source_checked=True, second_pass_checked=False,
               approved=False, submitted=False)
    validate(row)
    print(name, 'structure', structure_issues(row['original_long'], row['candidate_long']),
          'triage', triage(row)['issues'], 'surface', issues(row))
    rows.append(row)
(root / 'draft.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + chr(10))
