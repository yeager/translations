#!/usr/bin/env python3
"""Compare separately selected Swedish drafts with Debian descriptions."""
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
rows=json.loads((root/'DDTP-ubuntu-review-selection-codex034.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='python3-aiohttp-jinja2':
  l=wrap('Biblioteket aiohttp_jinja2 förenklar integreringen av mallar för Jinja2, en mallmotor för Python, i aiohttp.web, en HTTP-server för asyncio.')
  note='Clarify integration and component roles.'
 elif n=='python3-aplpy':
  s='Bibliotek för astronomiska diagram i Python'
  l=wrap('APLpy är en Python-modul för att skapa diagram av astronomiska bilddata i FITS-format med kvalitet för publicering. Modulen använder Matplotlib, ett kraftfullt och interaktivt diagrampaket. Den kan skapa filer i flera bildformat, däribland EPS, PDF, PS, PNG och SVG.')
  note='Clarify publication-quality plots.'
 elif n=='python3-astrodendro':
  l=wrap('Python 3-modulen ger ett enkelt sätt att beräkna dendrogram för observerade eller simulerade astronomiska data.')
  note='Correct noun form.'
 elif n=='python3-blazarclient':
  l=wrap('Blazar är en tjänst för resursbokning i OpenStack. Användare kan boka en viss typ och mängd resurser för en viss tidsperiod. Tjänsten hyr sedan ut resurserna enligt bokningarna.')+'\n .\n Följande två resurstyper stöds för närvarande:\n  * Beräkningsvärd – bokning och uthyrning av hela värdar\n  * Instans – bokning och uthyrning per instansstorlek\n .\n'+wrap('Detta paket innehåller klientens Python-modul och kommandoradsverktyg.')
  note='Restore resource list and clarify flavor.'
 elif n=='python3-booleanoperations':
  l=wrap('Booleska operationer på banor baserade på ett mycket snabbt bibliotek för polygonklippning.')
  note='Clarify polygon clipping.'
 elif n=='python3-bt2':
  l=wrap('Babeltrace 2-projektet erbjuder ett bibliotek med C-API, Python 3-bindningar och ett kommandoradsverktyg som gör det enkelt att visa, konvertera, omvandla och analysera spår.')+'\n .\n'+wrap('Detta paket tillhandahåller Python 3-bindningar till libbabeltrace2.')
  note='Clarify trace operations.'
 elif n=='python3-casa-formats-io':
  l=wrap('Paketet casa-formats-io läser data lagrade i CASA-format, exempelvis .image-datauppsättningar. Implementeringen är oberoende av casacore och använder det inte. Syftet är att ge effektiv åtkomst till data via dask-arrayer på olika plattformar och med alla moderna Python-versioner.')
  note='Correct array terminology and clarify access.'
 elif n=='python3-clustershell':
  l=wrap('Händelsebaserat Python-bibliotek för att köra kommandon parallellt på lokala eller avlägsna klusternoder beroende på val av motor och arbetarmekanismer.')
  note='Use conventional execution terminology.'
 elif n=='python3-cpl':
  s='Styr recept för ESO:s datapipeline (Python 3)'
  l=wrap('Modulen kan lista, konfigurera och köra CPL-baserade recept från Python 3. Indata, kalibreringsdata och utdata kan anges som FITS-filer eller som astropy-fits-objekt i minnet.')+'\n .\n'+wrap('Common Pipeline Library (CPL) består av ISO-C-bibliotek som ger en omfattande, effektiv och robust uppsättning programvaruverktyg. Den utgör en grund för automatiserad reduktion av astronomiska data.')+'\n .\n'+wrap('CPL gör det bland annat möjligt att skapa algoritmer för datareduktion som körs som tillägg (dynamiska bibliotek). Dessa kallas ”recept” och är en central del av CPL:s utvecklingsmiljö för datareduktion.')
  note='Clarify recipes and data reduction.'
 elif n=='python3-dbus-next':
  s='D-Bus-bibliotek på hög nivå för Python'
  l=reflow(l.replace('fullt utrustat','funktionsrikt').replace('DBus','D-Bus').replace('plugin-gränssnitt','tilläggsgränssnitt').replace('Desktop-användare','Skrivbordsanvändare').replace('interagera med','använda').replace('desktop-miljö','skrivbordsmiljö'))
  note='Normalize D-Bus and desktop terminology.'
 elif n=='python3-fife':
  l=wrap('FIFE står för Flexible Isometric Free Engine och är ett plattformsoberoende ramverk för spelutveckling skrivet i C++. Du kan skapa spel med hjälp av Python-gränssnitt. FIFE finns även som DLL eller statiskt bibliotek för användning med C++.')
  note='Clarify C++ library distribution.'
 elif n=='python3-flake8-import-order':
  s='flake8-tillägg för kontroll av importordning i Python'
  l=reflow(l.replace('Ett flake8- och Pylama-plugin','Ett tillägg för flake8 och Pylama').replace('Bara att de är grupperade och ordnade korrekt.','Det kontrollerar endast att de är grupperade och ordnade korrekt.').replace('sedan tredjepart','sedan tredjepartspaket').replace('och är utbyggbart','och kan byggas ut'))
  note='Clarify import grouping and style support.'
 elif n=='python3-http-ece':
  l=wrap('En enkel implementation av HTTP:s kodning av krypterat innehåll.')
  note='Clarify the scope of encrypted content encoding.'
 elif n=='python3-jinja2-time':
  l=reflow(l.replace('Denna tillägg','Detta tillägg').replace('aktuell datum och tid','aktuellt datum och klockslag').replace('i en given tidszon','i en angiven tidszon'))
  note='Correct agreement and date-time terminology.'
 elif n=='python3-jsonschema-path':
  l=wrap('Modulen tillhandahåller klassen SchemaPath som gör om JSON Schema till sökvägsliknande strukturer. De kan sedan genomsökas på ungefär samma sätt som sökvägar i pathlib.')
  note='Clarify traversal of schemas.'
 elif n=='python3-line-profiler':
  l=reflow(l.replace('LineProfiler kan ges funktioner att profilera, och det kommer att mäta tiden för exekveringen','Du kan ange funktioner som LineProfiler ska profilera. Det mäter då tiden för körningen').replace('radtid','körtiden per rad').replace('magic-kommando','specialkommando').replace('ett uttalande att utföra','en sats att köra'))
  note='Clarify per-line timing and IPython command.'
 elif n=='python3-metaconfig':
  s='Bibliotek för initiering av Python ConfigParser (Python 3)'
  l=wrap('Metaconfig är ett bibliotek för att centralisera Pythons ConfigParser-filer. Det är inspirerat av loggningsmodulen, där det är enkelt att skriva kod som använder loggning och vänta med att bestämma hur loggmeddelanden ska hanteras.')
  note='Clarify deferred configuration.'
 elif n=='python3-mpiplus':
  l=wrap('GPU-accelererat Python-ramverk för att utforska algoritmer för beräkning av fri energi vid alkemi.')
  note='Use natural Swedish for alchemical calculations.'
 elif n=='python3-opentracing':
  l=wrap('Detta bibliotek är ett API för OpenTracing på Python-plattformen.')+'\n .\n'+wrap('Det låter Python-program kommunicera med en OpenTracing-server.')+'\n .\n'+wrap('Detta paket innehåller Python 3-biblioteken.')
  note='Clarify platform API and version.'
 elif n=='python3-osrf-pycommon':
  l=wrap('Python-paket med vanligt förekommande kod och mönster. Det innehåller exempelvis färgläggning i ANSI-terminaler, insamling av färglagda utdata från program via subprocess och ett enkelt loggningssystem som utökar Pythons inbyggda loggningssystem.')
  note='Clarify common code and captured output.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-codex034.json',rows)
write('DDTP-ubuntu-proposals-codex034.json',proposals)
write('DDTP-ubuntu-equivalent-codex034.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
