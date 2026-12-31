#!/usr/bin/env python3
"""Compare selected Ubuntu drafts against Debian descriptions."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).resolve().parent
def wrap(s):
 return textwrap.fill(s,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paragraphs(*parts):
 return '\n .\n'.join(wrap(p) for p in parts)
def write(name,rows):
 (root/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((root/'DDTP-ubuntu-review-selection-025.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='python3-cyarray':
  r.update(comparison='held',comparison_note='Complex literal markup and nested lists require dedicated review.')
  continue
 if n=='python3-blake3':
  l=wrap('Python-bindningarna till den officiella Rust-implementationen av BLAKE3 bygger på PyO3. De ger åtkomst till alla funktioner i BLAKE3, inklusive utökningsbar utdata, nyckling och flertrådning. Det grundläggande API:et motsvarar Pythons standardmodul hashlib.')
  note='Clarify extendable output and keying terminology.'
 elif n=='python3-contextily':
  s='Geografiska kartplattor som bakgrund i Python'
  l=wrap('Contextily hämtar kartplattor från internet. Det kan lägga till dem som bakgrundskartor i matplotlib-figurer eller skriva dem till geografiska rasterfiler på disk. Avgränsningsrutor kan anges i både WGS84 (EPSG:4326) och sfärisk Mercator (EPSG:3857).')
  note='Clarify map tiles and coordinate systems.'
 elif n=='python3-flask-compress':
  l=wrap('Flask-Compress komprimerar HTTP-svar från en fristående Flask-applikation med gzip. Det kräver inga komplicerade inställningar för vissa MIME-typer som har nytta av komprimering, exempelvis HTML och JSON.')
  note='Clarify which responses are compressed.'
 elif n=='python3-fontpens':
  l=paragraphs('fontPens implementerar Pen-protokollet, som beskriver instruktioner för att rita glyfer. Protokollet har fastställts av RoboFabs och biblioteket är dess referensimplementation för hantering av UFO-filer.','API:et är också kompatibelt med Python-API:erna i FontForge och FontLab VI.')
  note='Clarify glyphs and protocol implementation.'
 elif n=='python3-healpy':
  s='HEALPix för sfäriska data – Python 3-gränssnitt'
  l=paragraphs('HEALPix står för Hierarchical Equal Area isoLatitude Pixelization of a sphere. Metoden delar upp en sfärisk yta i pixlar som alla täcker lika stor yta. Den används ofta för att lagra astronomiska bilder av hela himlen, främst kartor över den kosmiska mikrovågsbakgrunden.','Detta paket tillhandahåller ett Python 3-gränssnitt till C++-implementeringen av HEALPix.')
  note='Clarify equal-area pixels and Python interface.'
 elif n=='python3-hjson':
  l=paragraphs('JSON är lätt för människor att läsa och skriva ... i teorin. I praktiken ger JSON oss många möjligheter att göra misstag utan att vi ens märker det.','Hjson är ett syntaxtillägg till JSON. Det är INTE ett förslag om att ersätta JSON eller införliva tillägget i själva JSON-specifikationen. Det är avsett som ett användargränssnitt där människor kan läsa och redigera JSON-data innan de skickas till datorn.','Detta paket innehåller Python-bindningar för HJSON.')
  note='Clarify syntax extension.'
 elif n=='python3-mistralclient':
  l=l.replace('den sköter','det sköter').replace('uppgiftsrelationer','beroenden mellan uppgifterna').replace('utföringsordning','körordning').replace('istället','i stället').replace('parallellt','parallellt').replace('ett cli','ett kommandoradsgränssnitt')
  l='\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
  note='Clarify workflow dependencies and command-line interface.'
 elif n=='python3-mpv':
  s='Python-gränssnitt till mediaspelaren mpv'
  l=wrap('python-mpv är ett ctypes-baserat Python-gränssnitt till mediaspelaren mpv. Det ger dig mer eller mindre full kontroll över spelarens alla funktioner, precis som Lua-gränssnittet.')
  note='Remove promotional adjective from short description.'
 elif n=='python3-nxs':
  s='NeXus, vetenskapligt datafilformat – Python 3-bindning'
  l=paragraphs('NeXus är ett gemensamt dataformat för neutron-, röntgen- och myonforskning. Det utvecklas till en internationell standard av forskare och programmerare som företräder stora vetenskapliga anläggningar i Europa, Asien, Australien och Nordamerika för att underlätta samarbete kring analys och visualisering av neutron-, röntgen- och myondata.','Detta paket innehåller Python 3-bindningarna.')
  note='Clarify scientific domains.'
 elif n=='python3-pep8-naming':
  s='Kontroll av namnkonventioner enligt PEP 8 (flake8-tillägg för Python 3)'
  l=paragraphs('PEP 8 är en stilguide för Python-kod. Detta tillägg för flake8 kontrollerar att namnkonventionerna i PEP 8 följs. Även om modulen är skriven som ett tillägg för flake8 använder vissa verktyg den fristående.','Detta paket innehåller modulen för Python 3.')
  note='Clarify naming convention checks.'
 elif n=='python3-poetry-dynamic-versioning':
  s='Tillägg för dynamisk versionshantering i Poetry (Python)'
  l=paragraphs('Detta paket är ett tillägg för Poetry som möjliggör dynamisk versionshantering utifrån taggar i versionshanteringssystemet med hjälp av Dunamai.','Många olika versionshanteringssystem stöds, däribland Git och Mercurial.')
  note='Correct short description and clarify Dunamai.'
 elif n=='python3-pyraf':
  l=wrap('PyRAF är ett kommandospråk för att köra IRAF-uppgifter i en Python-liknande miljö. Det fungerar mycket likt IRAF CL men har uppdaterats med stöd för bland annat import av Python-moduler, parameterredigering i ett grafiskt gränssnitt och hjälp. Det kan importeras till Python så att du kan köra IRAF-kommandon från ett större skript.')
  note='Clarify graphical parameter editing.'
 elif n=='python3-rply':
  s='Parsergenerator i ren Python med stöd för RPython (Python 3)'
  l=paragraphs('Detta paket tillhandahåller en parsergenerator skriven i ren Python som också fungerar med RPython. Det är en mer eller mindre direkt portning av David Beazleys PLY med ett nytt offentligt API och stöd för RPython.','Detta paket innehåller endast Python 3-bindningar.')
  note='Clarify parser generator.'
 elif n=='python3-segno':
  s='Kodare för QR-koder och mikro-QR-koder i Python'
  l=paragraphs('Generator för QR-koder i ren Python utan beroenden.','Detta paket implementerar ISO/IEC 18004:2015(E) ”QR Code bar code symbology specification” och skapar enkelt QR-koder och mikro-QR-koder. Det stöder läget Structured Append, som delar upp ett meddelande över flera QR-koder.','Segno (italienska för ”tecken” eller ”symbol”) tillhandahåller flera serialiseringsformat, däribland Scalable Vector Graphics (SVG), Encapsulated PostScript (EPS), Portable Network Graphics (PNG), Portable Document Format (PDF), Netpbm (PAM, PBM, PPM), LaTeX (PGF/TikZ), X PixMap (XBM) och X Bitmap (XPM). Ingen av dessa serialiserare kräver något externt bibliotek. Dessutom finns flera högnivåfunktioner för att skapa QR-koder med kontaktuppgifter (vCard, MeCard), EPC QR-koder eller Wi-Fi QR-koder.')
  note='Correct agreement and QR code terminology.'
 elif n=='python3-specutils':
  l=wrap('Paketet specutils implementerar basklasser och verktyg för att arbeta med astronomiska spektra i Python och Astropy-projektet. Det är tänkt att så småningom införlivas i paketet astropy men utvecklas tills vidare separat.')
  note='Clarify intended future merger.'
 elif n=='python3-stamina':
  l=l.replace('ett omslag','ett omslagsbibliotek').replace('göra rätt som standard','välja lämpligt beteende som standard').replace('automatiskt asynkront stöd','automatiskt stöd för asynkron körning')
  l='\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
  note='Clarify default behavior and asynchronous support.'
 elif n=='python3-transforms3d':
  l=wrap('Python-kod för att konvertera mellan geometriska transformationer.')+'\n .\n'+wrap('Sammansättning av rotationer, skalningar, skjuvningar och translationer till en affin matris. Uppdelning av en affin matris i rotationer, skalningar, skjuvningar och translationer. Konvertering mellan olika representationer av rotationer, däribland:')+'\n  * 3 × 3-rotationsmatriser\n  * Eulervinklar\n  * kvaternioner'
  note='Clarify affine transformations and restore the list.'
 elif n=='python3-unyt':
  l=paragraphs('Det kan vara förvirrande att skriva kod som hanterar data med enheter. En funktion kan returnera en array, men med vanliga NumPy-arrayer går det inte enkelt att avgöra vilka enheter data har utan att känna till dem i förväg.','Paketet unyt (uttalas som ”unit”) tillhandahåller en underklass till NumPys ndarray-klass som håller reda på enheter.')
  note='Clarify unit-aware subclass.'
 elif n=='python3-wdlparse':
  l=wrap('Ett Python-paket som tillhandahåller de genererade WDL-parserna för Hermes och ANTLR 4.')
  note='Clarify generated parsers and project spelling.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-025.json',rows)
write('DDTP-ubuntu-proposals-025.json',proposals)
write('DDTP-ubuntu-equivalent-025.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent),'held',sum(r['comparison']=='held' for r in rows))
