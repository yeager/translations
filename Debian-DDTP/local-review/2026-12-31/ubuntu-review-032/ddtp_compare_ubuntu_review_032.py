#!/usr/bin/env python3
"""Compare source-matched Swedish drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).resolve().parent
def wrap(s):
 return textwrap.fill(s,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def reflow(s):
 return '\n .\n'.join(wrap(' '.join(p.split())) for p in s.split('\n .\n'))
def write(name,rows):
 (root/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((root/'DDTP-ubuntu-review-selection-032.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='python3-galpy':
  l=wrap('Python 3-modul som stöder banintegration i olika potentialer, utvärdering och sampling av olika fördelningsfunktioner samt beräkning av aktionsvinkelkoordinater för alla statiska potentialer.')
  note='Clarify the supported calculations.'
 elif n=='python3-grib':
  l=reflow(l.replace('version 1 och 2','utgåva 1 och 2').replace('Europeiska centrumet','Europeiska centret'))
  note='Clarify GRIB editions and institution name.'
 elif n=='python3-iminuit':
  s='Robust Python-bibliotek för minimering baserat på MINUIT2'
  l=wrap('iminuit är ett Jupyter-kompatibelt Python-gränssnitt till C++-biblioteket MINUIT2. Det kan användas som en allmän, robust metod för att minimera funktioner, men används oftast för att anpassa modeller till data genom maximum likelihood och för att uppskatta parameterfel med hjälp av likelihoodprofilanalys.')
  note='Clarify likelihood fitting and parameter uncertainties.'
 elif n=='python3-ioctl-opt':
  l=wrap('En Python-variant av Linux-filen asm-generic/ioctl.h med funktioner för att beräkna opt-argumentet till fcntl.ioctl. Det gör det möjligt att återskapa drivrutinskod som beräknar ioctl-kommandonummer med ett minimum av magiska konstanter och skillnader mot C-koden.')+'\n .\n'+wrap('Storleksargumentet stöder ctypes-typer och instanser, memoryview, bytearray, struct.Struct och array.array.')
  note='Clarify argument and supported types.'
 elif n=='python3-ironicclient':
  l=reflow(l.replace('istället','i stället').replace('fork av','förgrening av').replace('bare metal-hypervisor-API','API för bare metal-hypervisorer').replace('plugins','tillägg').replace('ett Python API','ett Python-API').replace('ett skal-kommando','ett skalkommando').replace('interagera med','använda'))
  note='Clarify API and command-line terminology.'
 elif n=='python3-ndg-httpsclient':
  s='Utökat HTTPS-stöd för httplib och urllib2 med PyOpenSSL (Python 3)'
  l=reflow(l.replace('Detta är Python3-paketet','Detta är Python 3-paketet'))
  note='Normalize Python version and agreement.'
 elif n=='python3-objgraph':
  l=reflow(l.replace('ett modul','en modul').replace('som ansvarar för stora objektträd','som ligger bakom stora objektträd'))
  note='Correct agreement and clarify root references.'
 elif n=='python3-onnx':
  s='Öppet format för neurala nätverk (ONNX) (Python)'
  l=reflow(l.replace('ett öppet källkodsformat','ett öppet format').replace('inbyggda operatörer','inbyggda operatorer').replace('innovationshastigheten inom AI-samhället','innovationstakten inom AI-området'))
  note='Clarify format and operator terminology.'
 elif n=='python3-pebble':
  s='Gränssnitt för trådar och processer'
  l=wrap('Pebble tillhandahåller ett smidigt API för att hantera trådar och processer i en applikation.')
  note='Describe the functionality in the short description.'
 elif n=='python3-pendulum':
  s='Enklare hantering av datum och tider i Python'
  l=wrap('Pythons inbyggda datetime räcker i enkla fall. Pendulum erbjuder ett renare och mer lättanvänt API som fortfarande bygger på standardbiblioteket. Det är fortfarande datetime, fast bättre.')
  note='Preserve datetime as the module name.'
 elif n=='python3-plyvel':
  l=wrap('Plyvel ger tillgång till större delen av LevelDB:s C++-API och lägger till egna funktioner. Utöver att hämta, lägga in och radera data kan du använda skrivbatcher, ögonblicksbilder av databaser, flexibla iteratorer, databaser med prefix, Bloomfilter, egna cachestorlekar och egna jämförelsefunktioner.')
  note='Clarify snapshots, cache sizes and comparators.'
 elif n=='python3-proselint':
  s='Bibliotek och kommandoradsverktyg för språkgranskning (Python 3)'
  l=wrap('Proselint samlar skrivråd från framstående författare och redaktörer och gör dem tillgängliga som förslag från ett granskningsverktyg för löptext.')+'\n .\n'+wrap('Detta paket installerar biblioteket och programmet proselint för Python 3.')
  note='Clarify prose linting.'
 elif n=='python3-pulsectl':
  s='Synkront högnivågränssnitt och ctypes-bindningar till PulseAudio'
  l=wrap('Ett blockerande högnivågränssnitt och ctypes-baserade bindningar för PulseAudio (libpulse), avsedda för enkel synkron Python-kod.')+'\n .\n'+wrap('Gränssnitten är främst avsedda för mixerliknande reglage och inspektionsfunktioner, till skillnad från exempelvis överföring av ljudsamplingar för uppspelning eller spelarliknande klienter.')
  note='Clarify synchronous blocking interfaces.'
 elif n=='python3-pygeoif':
  l=wrap('PyGeoIf tillhandahåller ett GeoJSON-liknande protokoll för geospatiala vektordata (GIS).')+'\n .\n'+wrap('Du kan använda pygeoif som utgångspunkt när du bygger ett eget geospatialt bibliotek med stöd för detta protokoll.')+'\n .\n'+wrap('Pygeoif kan ses som en mycket lättviktig variant av shapely. Det låter dig skapa geometrier och utföra grundläggande operationer, som att läsa och skriva geometrier i WKT, skapa linjesträngar av punkter, polygoner av linjära ringar och multipolygoner av polygoner. Det är inspirerat av shapely och implementerar geometrierna på ett sätt som känns bekant för den som använder shapely.')
  note='Correct the ultralight comparison and geometry operations.'
 elif n=='python3-pygtail':
  s='Läs olästa rader i loggfiler (Python 3)'
  l=reflow(l.replace('har roterats','har roterats').replace('Detta har liknande funktionalitet som','Det har funktioner som liknar dem i'))
  note='Clarify log rotation and tool comparison.'
 elif n=='python3-pymatgen':
  s='Python Materials Genomics för materialanalys'
  l=l.replace('1.Mycket','1. Mycket').replace('2. Omfattande','2. Omfattande').replace('3. Kraftfulla','3. Kraftfulla').replace('4. Elektroniska','4. Elektroniska').replace('5. Integration','5. Integration').replace('pymtgen','pymatgen')
  l=l.replace('funktionerna:','funktionerna:'); l=reflow(l)
  note='Correct module spelling and list numbering.'
 elif n=='python3-pyzbar':
  l=wrap('Läser endimensionella streckkoder och QR-koder med libzbar. Fungerar med bilder i PIL/Pillow, arrayer i OpenCV/numpy och råa byte. Avkodar även streckkodernas positioner.')
  note='Clarify supported inputs and barcode locations.'
 elif n=='python3-radio-beam':
  s='Python-verktyg för läsning och bearbetning av radiostrålar'
  l=wrap('Radio Beam är en enkel verktygslåda för att läsa strålinformation från FITS-huvuden och bearbeta strålar. Exempel på användning är faltning, defaltning och omvandling mellan enheterna Jy och K.')
  note='Clarify beam operations and FITS headers.'
 elif n=='python3-sdnotify':
  s='Systemds protokoll för tjänstemeddelanden i ren Python'
  l=reflow(l.replace('en ren Python-implementering av systemd sd_notify-protokollet','en implementation av systemds sd_notify-protokoll i ren Python').replace('har startats','har startat färdigt'))
  note='Clarify service startup completion.'
 elif n=='python3-siphash24':
  l=reflow(l.replace('C-baserad implementation','implementation i C').replace('stöd för strömmande data','stöd för strömmande bearbetning'))
  note='Clarify implementation and streaming support.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-032.json',rows)
write('DDTP-ubuntu-proposals-032.json',proposals)
write('DDTP-ubuntu-equivalent-032.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
