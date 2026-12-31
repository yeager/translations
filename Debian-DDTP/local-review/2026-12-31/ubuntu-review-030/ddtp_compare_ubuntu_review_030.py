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
rows=json.loads((root/'DDTP-ubuntu-review-selection-030.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='python3-lasso':
  l=wrap('Lasso implementerar Liberty Alliance och relaterade protokoll för identitetsfederation mellan nätverk, enkel inloggning och andra webbtjänster. De viktigaste specifikationerna som biblioteket implementerar är ID-FF, ID-WSF och SAML.')+'\n .\n'+wrap('Detta paket innehåller Python-bindningar till liblasso som behövs för att använda lasso i Python-applikationer.')
  note='Clarify identity federation and bindings.'
 elif n=='python3-lmdb':
  l=wrap('Lightning Memory-Mapped Database (LMDB) är ett mycket snabbt och kompakt inbäddat datalager för nyckel-värdepar, utvecklat för OpenLDAP-projektet. Det använder minnesmappade filer och har läsprestanda som en ren minnesdatabas samtidigt som det erbjuder samma beständighet som vanliga diskbaserade databaser. Storleken begränsas endast av det virtuella adressutrymmet, inte av mängden fysiskt RAM-minne.')+'\n .\n'+wrap('Detta paket innehåller Python 3-tilläggsmodulen ”lmdb”.')
  note='Clarify key-value storage and address-space limits.'
 elif n=='python3-multipletau':
  s='Multiple-tau-algoritm för Python 3 och NumPy'
  l=wrap('Multiple-tau-korrelation beräknas på en logaritmisk skala. Färre datapunkter behöver då beräknas, vilket gör metoden mycket snabbare än vanlig korrelation på en linjär skala, exempelvis numpy.correlate.')+'\n .\n En referens finns på nätet:\n http://paulmueller.github.io/multipletau'
  note='Clarify logarithmic correlation and preserve the identifier.'
 elif n=='python3-parfive':
  s='Parallell nedladdning av filer via HTTP och FTP för Python'
  l=wrap('Parfive är ett litet bibliotek för nedladdning av filer. Det tillhandahåller ett enkelt API för att köa filer för nedladdning och ge användaren tydlig återkoppling om pågående nedladdningar. Det erbjuder också ett tydligt gränssnitt för att granska misslyckade nedladdningar.')+'\n .\n'+wrap('Parfive stöder nedladdning via HTTP eller FTP med hjälp av aiohttp och aioftp.')
  note='Correct short description and clarify feedback.'
 elif n=='python3-pdm':
  s='Verktyg för hantering av Python-paket, nästa generation'
  l=wrap('PDM är tänkt att vara ett verktyg av nästa generation för hantering av Python-paket. Om Pipenv eller Poetry fungerar bra för dig och du inte vill införa en annan pakethanterare kan du fortsätta använda den. Om du saknar något i dessa verktyg kan det finnas i pdm.')+'\n .\n Viktiga funktioner:\n  * Frivilligt stöd för PEP 582, helt utan virtualenv\n  * Enkel och snabb beroendelösare, främst för stora binära distributioner\n  * Byggbakände för PEP 517\n  * Projektmetadata enligt PEP 621\n  * Flexibelt och kraftfullt tilläggssystem\n  * Mångsidiga användarskript\n  * Valfri central installationscache som i pnpm'
  note='Correct agreement and restore feature list.'
 elif n=='python3-pem':
  l=wrap('pem är en Python-modul för att tolka och dela upp PEM-filer, det vill säga Base64-kodade DER-nycklar och certifikat.')+'\n .\n'+wrap('pem försöker inte tolka certifikatdata på något sätt.')+'\n .\n'+wrap('Utöver den vanliga tolkningskoden innehåller pem hjälpfunktioner för Twisted som sparar mycket rutinmässig kod.')
  note='Clarify parsing without interpreting certificate data.'
 elif n=='python3-piexif':
  l=wrap('Piexif är ett bibliotek i ren Python för hantering av EXIF-data.')+'\n .\n'+wrap('Piexif innehåller verktyg för att extrahera, skapa, ändra, konvertera och skriva EXIF-data till JPEG-, WebP- och TIFF-filer.')
  note='Clarify EXIF operations.'
 elif n=='python3-plaster-pastedeploy':
  s='Tillägg för PasteDeploy-formatet till plaster (Python 3)'
  l=wrap('plaster är ett gränssnitt för att läsa godtyckliga konfigurationsfilformat. Det definierar ett gemensamt API som applikationer kan använda för att läsa in konfigurationsinställningar.')+'\n .\n'+wrap('plaster_pastedeploy är ett plaster-tillägg som tillhandahåller en plaster.Loader för att tolka ini-filer enligt PasteDeploys standard. Det stöder WSGI-protokollet i plaster genom att implementera gränssnittet plaster.protocols.IWSGIProtocol.')+'\n .\n'+wrap('Detta paket innehåller Python 3-versionen av modulen.')
  note='Clarify loader and preserve protocol identifiers.'
 elif n=='python3-pointpats':
  l=l.replace('utföra bananalyser','utföra omloppsanalyser')
  l=reflow(l); note='Use spatial analysis terminology.'
 elif n=='python3-pyaxmlparser':
  l=wrap('Ett enkelt bibliotek i Python för att tolka Androids XML-filer. Det gör det möjligt att tolka filerna utan att dra in större beroenden, till skillnad från tolkar som Androguard.')
  note='Clarify parsing and dependencies.'
 elif n=='python3-pydecorate':
  l=wrap('Pydecorate är ett paket för att dekorera PIL-bilder med logotyper, texter och färgskalor.')+'\n .\n'+wrap('Det ingår i PyTroll-paketsviten.')
  note='Clarify package suite.'
 elif n=='python3-pymsgbox':
  s='Enkla meddelanderutor som i JavaScript, i ren Python'
  l=wrap('En enkel, plattformsoberoende modul i ren Python för meddelanderutor av samma slag som i JavaScript.')
  note='Clarify message boxes.'
 elif n=='python3-pyproject-metadata':
  l=wrap('Projektet innehåller ingen tolk för pyproject.toml med PEP 621-metadata.')+'\n .\n'+wrap('När det får en Python-datastruktur som representerar redan tolkade PEP 621-metadata validerar det dessa och skapar en metadatafil som följer PEP 643, exempelvis PKG-INFO.')
  note='Clarify input is already parsed.'
 elif n=='python3-pyqt6.qtstatemachine':
  s='Python-bindningar till Qt 6-modulen StateMachine'
  l=wrap('Qt State Machine API ger funktioner för att skapa tillståndsmaskiner från SCXML-filer. Det stöder också datamodeller och körbart innehåll.')+'\n .\n'+wrap('Detta paket innehåller QtStateMachine-modulen i PyQt6.')
  note='Clarify Qt module and capabilities.'
 elif n=='python3-taskw':
  l=wrap('Detta är ett Python-API för kommandoradsverktyget taskwarrior. Det använder kommandona task export och task import för att hantera uppgiftsdatabasen.')+'\n .\n'+wrap('Med bindningarna kan du visa, lägga till, uppdatera, radera och slutföra uppgifter samt läsa taskwarrior-konfigurationen.')+'\n .\n'+wrap('Detta paket innehåller taskw för Python 3.')
  note='Clarify supported task operations.'
 elif n=='python3-typechecks':
  l=reflow(l.replace('den typ som en variabel kan ha','den typ som en variabel får ha').replace('itereras (loopas) igenom','gå att iterera över'))
  note='Clarify runtime type constraints.'
 elif n=='fonts-freefarsi':
  s='Persiska TrueType-typsnitt från FreeFarsi'
  l=wrap('FPF-projektet syftar till att tillhandahålla ett fritt persiskt TrueType-typsnitt som täcker dess del av ISO 10464/Unicode UCS (Universal Characters Set).')
  note='Clarify free typeface and script.'
 elif n=='fonts-kaushanscript':
  l=reflow(l.replace('är Kaushan Script oförfinat','är Kaushan Script avsiktligt oförfinat').replace('blir det mer naturligt','behåller typsnittet ett naturligare uttryck').replace('Och medan','Medan'))
  note='Clarify typeface design and readability.'
 elif n=='fonts-kiloji':
  s='Japanskt handskriftslikt TrueType-typsnitt av kilo'
  l=wrap('I kilo-ji är ”kilo” namnet på upphovspersonen till typsnitten och ”ji” betyder ”tecken” på japanska.')+'\n .\n Detta paket består av fyra typsnitt.\n  - kiloji.ttf\n  - kiloji_p.ttf (kiloji Proportional)\n  - kiloji_b.ttf (kiloji Bold)\n  - kiloji_d.ttf (kiloji Diet)'
  note='Correct agreement and restore file list.'
 elif n=='fonts-lao':
  l=wrap('Detta paket innehåller typsnitt som lämpar sig för att visa text på lao.')
  note='Clarify language name.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-030.json',rows)
write('DDTP-ubuntu-proposals-030.json',proposals)
write('DDTP-ubuntu-equivalent-030.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
