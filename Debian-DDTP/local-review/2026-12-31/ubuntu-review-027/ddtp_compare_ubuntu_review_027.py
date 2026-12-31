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
rows=json.loads((root/'DDTP-ubuntu-review-selection-027.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='fonts-hermit':
  s='Monospatierat Hermit-typsnitt för programmering'
  l=wrap('Det här är ett monospatierat typsnitt som har utformats för att vara tydligt, funktionellt och mycket läsbart. Fokus vid utformningen låg på programmering. Varje glyf har noggrant planerats och beräknats enligt fastställda principer och regler. Därför är Hermit enhetligt och regelbundet.')
  note='Clarify monospaced design and glyph terminology.'
 elif n=='fonts-joscelyn':
  l=l.replace('Den här typsnitt är baserad','Det här typsnittet bygger').replace('producerade kopian','framställde avskriften').replace('Det är, såvitt man vet, det enda försöket att producera en exakt och kompromisslös reproduktion av den notoriskt svåra renässansens sekreterarstil','Det är, såvitt man vet, det enda försöket att återge renässansens svårtolkade sekreterarstil exakt och utan förenklingar').replace('det här typsnitt,','det här typsnittet,')
  l=reflow(l); note='Correct agreement and clarify the historical handwriting.'
 elif n=='fonts-klaudia-berenika':
  l=wrap('De här typsnitten är Unicode-typsnitt som stöder språk som skrivs med det latinska alfabetet och dess varianter. Båda typsnitten finns i fyra vikter, Book, Regular, Demi och Bold.')
  note='Correct agreement and font weight terminology.'
 elif n=='fonts-levien-typoscript':
  s='Nytolkning av det klassiska ATF Typo Script'
  l=l.replace('Hilbert-rum','Hilbertrum').replace('teckensnittet i TeX','typsnittet av detta slag i TeX').replace('Linjerna i Typo Script-digitaliseringen är mycket mer fina och raffinerade','Strecken i den digitala versionen av Typo Script är mycket finare och mer förfinade').replace('18 pt metall','metalltypsnittet på 18 punkter').replace('normalstorlek på 10 pt och en underindexstorlek på 7 pt','normalstorleken 10 punkter och underindex på 7 punkter').replace('Vid någon tidpunkt kommer den digitala anpassningen av ATF:s optiska skalningsteknik att fungera','När den digitala anpassningen av ATF:s teknik för optisk skalning fungerar').replace('vilket gör','gör det')
  l=reflow(l); note='Clarify optical sizing and metal type.'
 elif n=='fonts-lohit-deva-nepali':
  l=wrap('Det här paketet innehåller Lohit TrueType-typsnittet för nepali. Det har skilts ut från paketet fonts-lohit-devanagari.')
  note='Clarify package split.'
 elif n=='fonts-routed-gothic':
  s='Tydligt typsnitt för ritningar, skyltar och tangentbord i äldre stil'
  l=wrap('En tydlig utformning av en vanlig bokstavsstil som förekom på tekniska ritningar, graverade kontorsskyltar, dator- och skrivmaskinstangentbord samt i vissa serietidningar och flyginstrument från mitten av 1900-talet.')
  note='Clarify lettering uses and historical context.'
 elif n=='fonts-spleen':
  s='Monospatierat typsnitt för konsoler och terminaler'
  l=wrap('Det här är ett vektoriserat, monospatierat bitmappstypsnitt för konsoler och terminaler.')+'\n .\n'+wrap('Alla storlekar innehåller samtliga tecken i ISO/IEC 8859-1 (Unicode-blocken Basic Latin och Latin-1 Supplement), Latin Extended-A samt blocken Box Drawing, Block Elements och Braille Patterns, med undantag för versionerna 5x8 och 6x12.')+'\n .\n'+wrap('På grund av begränsningar i teckenstorleken innehåller 5x8-versionen endast utskrivbara ASCII-tecken, Unicode-blocket Braille Patterns och tunna linjetecken ur Box Drawing.')
  note='Clarify Unicode block names and font sizes.'
 elif n=='fonts-topaz-unicode':
  s='Amiga 500-typsnittet ”Topaz” uppdaterat för 2000-talet'
  note='Correct agreement in the short description.'
 elif n=='pcb-rnd-doc':
  l=wrap('Användarhandbok (HTML) och manualsidor.')
  note='Distinguish manual pages from manuals.'
 elif n=='python3-aiohttp-retry':
  l=wrap('Detta paket innehåller aiohttp-retry, ett Python 3-bibliotek som utökar aiohttp med stöd för nya försök.')
  note='Clarify Python version and retries.'
 elif n=='python3-box':
  l=wrap('Box är utformat för att enkelt och transparent kunna ersätta ordböcker genom Pythons duck-typning och ger åtkomst via punktnotation. Underordnade ordböcker och ordböcker som tilldelas efter initieringen konverteras automatiskt till Box-objekt. Med .to_dict() kan du återföra objektet och alla underordnade objekt till vanliga ordböcker.')
  note='Clarify dictionary replacement and conversion.'
 elif n=='python3-emcee':
  s='Affint invariant MCMC-ensemblesampling för Python 3'
  l=wrap('emcee är en utbyggbar implementation i ren Python av Goodman och Weares affint invarianta ensemblesampler för Markovkedje-Monte Carlo (MCMC). Den är utformad för bayesiansk parameteruppskattning.')
  note='Clarify affine invariance and MCMC.'
 elif n=='python3-enet':
  s='Python 3-gränssnitt till ENet-biblioteket'
  l=wrap('python-enet tillhandahåller ett tunt gränssnitt till nätverksbiblioteket ENet. ENet är ett tunt lager som ger tillförlitlig kommunikation över UDP.')
  note='Preserve ENet capitalization and clarify wrapper.'
 elif n=='python3-genetic':
  s='Genetiska algoritmer i Python'
  l=reflow(l.replace('Python3-genetic','Python3-genetic').replace('Python3,','Python 3,').replace('några demos','några demonstrationsprogram').replace('det välkända TSP (Travelling Salesman Problem)','det välkända handelsresandeproblemet (TSP, Travelling Salesman Problem)').replace('speciella "magiska" generna','särskilda ”magiska” generna'))
  note='Clarify demonstration and travelling salesman terminology.'
 elif n=='python3-gengeo':
  l=wrap('DEMGenGeo är ett bibliotek för att skapa geometrifiler för ESyS-Particle. Det ger ett praktiskt sätt att skapa godtyckliga geometrier av enkla sfäriska partiklar och odelbara partikelkluster. Ett LSMGenGeo-skript i Python anger geometrin som ska skrivas till en textfil och filens format. Geometrifilen kan sedan läsas av ett ESyS-Particle-skript.')
  note='Clarify geometry specification and output format.'
 elif n=='python3-gql':
  l=reflow(l.replace('websockets','WebSocket').replace('anpassade skalärer och enummer','anpassade skalärer och uppräkningstyper').replace('förfrågningar','förfrågningar').replace('dynamisk komposition av','dynamiskt skapande av'))
  note='Clarify GraphQL type and transport terminology.'
 elif n=='python3-icecream':
  l=wrap('iceCream är ett litet bibliotek för söt och krämig felsökning. Brukar du använda print() eller log() för att felsöka din kod? Det gör du förstås. IceCream, förkortat ic, gör felsökning med print lite trevligare.')
  note='Preserve playful tone without literal food metaphor in closing.'
 elif n=='python3-milc':
  s='Python 3-ramverk för kommandoradsprogram med färdiga standardval'
  l=wrap('MILC är ett ramverk för att skriva kommandoradsprogram i Python 3.7+. Det ger följande funktioner för moderna kommandoradsverktyg direkt vid installation:')+'\n .\n'+'\n'.join('  * '+x for x in [
  'Tolkning av kommandoradsargument med eller utan underkommandon',
  'Automatisk tabbkomplettering med argcomplete',
  'Konfigurationsfil vars värden kan åsidosättas med kommandoradsalternativ',
  'ANSI-färger med colorama, även i Windows',
  'Loggning till stderr och/eller en fil med ANSI-färger',
  'Enkel utskrift till stdout med ANSI-färger',
  'Färgade emoji som skiljer mellan typer av loggmeddelanden',
  'Trådsäkerhet',
  'Fler än 60 inbyggda animerade aktivitetsindikatorer och möjlighet att lägga till egna'])
  note='Restore list structure and clarify command-line defaults.'
 elif n=='python3-mouseinfo':
  l=wrap('Ett program som visar XY-position och RGB-färginformation för pixeln under muspekaren. Det är användbart vid planering av GUI-automatisering.')
  note='Clarify pixel location.'
 if n=='python3-milc':
  l=l.replace('indikatorer och möjlighet att lägga till egna','indikatorer och möjlighet\n    att lägga till egna')
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-027.json',rows)
write('DDTP-ubuntu-proposals-027.json',proposals)
write('DDTP-ubuntu-equivalent-027.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
