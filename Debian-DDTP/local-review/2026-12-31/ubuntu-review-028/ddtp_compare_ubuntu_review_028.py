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
rows=json.loads((root/'DDTP-ubuntu-review-selection-028.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='python3-numpysane':
  s='Förenklade grundfunktioner för NumPy'
  l=wrap('numpysane är en samling grundläggande rutiner som förenklar användningen av NumPy. Detta paket tillhandahåller Python 3-modulen.')
  note='Clarify basic routines and package version.'
 elif n=='python3-phx-class-registry':
  l=wrap('ClassRegistry kombinerar mönstren Registry och Factory.')+'\n .\n '+ '\n .\n'.join([
  ' Denna modul gör det möjligt att:',
  '  - definiera globala fabriker som skapar nya klassinstanser utifrån konfigurerbara nycklar\n  - enkelt skapa kraftfulla tjänsteregister\n  - integrera med setuptools system för entry_points så att register kan utökas med tredjepartsbibliotek',
  ' Detta paket innehåller Python 3-versionen av modulen class_registry.'])
  note='Clarify registry integration and restore list structure.'
 elif n=='python3-pycifrw':
  l=l.replace('CIF-filer (Crystallographic  Information Format)','CIF-filer (Crystallographic Information Format)')
  note='Normalize the format name.'
 elif n=='python3-pylev':
  s='Levenshtein-implementation i ren Python'
  l=' En Levenshtein-implementation i ren Python. Baserad på kodexemplen på Wikipedia:\n http://en.wikipedia.org/wiki/Levenshtein_distance.'
  note='Clarify implementation and preserve source URL.'
 elif n=='python3-pylint-flask':
  l=wrap('Detta tillägg förbättrar Pylints statiska kodanalys av applikationer som använder Flask, ett webbramverk för Python.')+'\n .\n'+wrap('Detta paket innehåller tillägget för Pylint som körs på Python 3.')
  note='Clarify static analysis of application code.'
 elif n=='python3-pytweening':
  s='Samling funktioner för interpolering i animationer'
  l=' En samling funktioner för interpolering (även kallad easing) i Python.\n Mer information finns i blogginlägget\n https://inventwithpython.com/blog/2024/02/20/make-lively-movement-animation-with-pytweenings-tweening-functions/\n och i Nordic Game Jam-föreläsningen av Martin Jonasson och Petri Purho:\n https://youtu.be/Fy0aCDmgnxg?si=8pgITaxjJSKFyBuB&t=159'
  note='Clarify animation interpolation and preserve URLs.'
 elif n=='python3-pyvirtualdisplay':
  s='Python-gränssnitt till Xvfb, Xephyr och Xvnc'
  l=wrap('pyvirtualdisplay är ett Python-gränssnitt till Xvfb, Xephyr och Xvnc.')+'\n .\n'+wrap('Detta paket innehåller Python 3-versionen av pyvirtualdisplay.')
  note='Correct grammatical agreement and clarify wrapper.'
 elif n=='python3-pyzoltan':
  s='Python-gränssnitt till databiblioteket Zoltan'
  l=wrap('PyZoltan är, som namnet antyder, ett Python-gränssnitt till Zoltans bibliotek för datahantering.')+'\n .\n'+wrap('PyZoltan tillhandahåller endast gränssnitt till vissa rutiner och objekt. Följande funktioner i Zoltan stöds:')+'\n .\n  - Dynamisk lastbalansering med geometriska algoritmer\n  - Ostrukturerad punkt-till-punkt-kommunikation\n  - Distribuerade datakataloger'
  note='Clarify wrapped routines and restore list structure.'
 elif n=='python3-qasync':
  s='Implementering av händelseslingan i PEP 3156 för Qt'
  l=wrap('qasync gör det möjligt att använda korutiner i PyQt/PySide-applikationer genom att implementera händelseslingan i PEP 3156.')+'\n .\n'+wrap('qasync är en förgrening av asyncqt, som i sin tur är en förgrening av quamash. Må den leva längre än sina föregångare.')
  note='Clarify event loop and project ancestry.'
 elif n=='python3-radix':
  s='Radixträdsimplementering för IPv4- och IPv6-nätverk (Python 3)'
  l=l.replace('radix-träd','radixträd').replace('Radix-trädet','Radixträdet').replace('radix-trädkod','radixträdskod').replace('routingtabeller','routningstabeller').replace('py-radix implementering','py-radix-implementering').replace('sökningar av innehållande nätverk','sökningar efter nätverk som innehåller en given adress')
  l=reflow(l); note='Clarify prefix tree lookups and compound nouns.'
 elif n=='python3-rst2ansi':
  l=wrap('Projektet rst2ansi är en Python-modul för att rendera RST-dokument (reStructuredText) till strängar med ANSI-escapesekvenser för visning i en terminal.')+'\n .\n'+wrap('Detta är Python 3-versionen av paketet.')
  note='Clarify terminal escape sequences.'
 elif n=='python3-simpy':
  s='Processbaserat simuleringspaket i Python (Python 3)'
  l=wrap('SimPy är ett processbaserat språk för simulering av diskreta händelser, baserat på standard-Python.')+'\n .\n'+wrap('Det ger den som bygger modellen komponenter för en simuleringsmodell. Dessa omfattar processer för aktiva komponenter som kunder, meddelanden och fordon samt resurser för passiva komponenter med begränsad kapacitet som kan bli flaskhalsar, exempelvis servrar, kassor och tunnlar. Det tillhandahåller också övervakningsvariabler för insamling av statistik. SimPy har omfattande möjligheter att rita diagram.')+'\n .\n'+wrap('Detta paket innehåller Python 3-versionen av SimPy.')
  note='Clarify discrete-event simulation and resource bottlenecks.'
 elif n=='python3-standard-pipes':
  s='pipes från Pythons standardbibliotek (Python 3)'
  l=wrap('pipes var en del av Pythons standardbibliotek men har tagits bort från Python. Se PEP 594.')
  note='Preserve the module name.'
 elif n=='python3-typing-inspect':
  s='API för typinspektion vid körning i Python'
  l=wrap('Modulen typing-inspect definierar ett experimentellt API för att vid körning inspektera typer som definieras i Pythons standardmodul typing.')
  note='Clarify runtime inspection.'
 elif n=='python3-urwid-readline':
  s='Textredigering för urwid med Readline-genvägar'
  l=wrap('En komponent för redigering av textrutor i urwid som stöder Readline-genvägar som:')+'\n  - Hoppa till början av raden (Ctrl + A)\n  - Flytta ett tecken bakåt (Ctrl + B)\n  - Radera ett tecken (Ctrl + D)\n  - Radera ett ord (Meta + D)\n  - Hoppa till slutet av raden (Ctrl + E)\n och fler.'
  note='Restore shortcut list and clarify widget.'
 elif n=='fonts-averia-serif-gwf':
  l=wrap('Avería är en Unicode-typsnittsfamilj som skapats utifrån genomsnittet av alla typsnitt på upphovspersonens dator. Alla mått är resultatet av en genomsnittsberäkning. Processen beskrivs på http://iotic.com/averia/.')+'\n .\n'+wrap('Avería Sans finns i stilarna Regular, Bold, Italic, Bold Italic, Light och Light Italic, baserade på de seriffsa typsnitten bland de 508 typsnitten på upphovspersonens dator.').replace('seriffsa','sansserif')
  note='Restore truncated text and correct sans-serif terminology.'
 elif n=='fonts-essays1743':
  l=wrap('Det här typsnittet bygger på det typsnitt som användes i en engelsk översättning av Montaignes essäer från 1743. Det innehåller normal, fet, kursiv och fet kursiv stil för 817 tecken. Dessa omfattar alla tecken i ASCII, Latin-1 och Latin Extended A, vissa i Latin Extended B (främst de som bygger på romerska bokstäver) och en rad andra tecken, exempelvis ovanliga skiljetecken och siffror.')
  note='Correct agreement and character coverage.'
 elif n=='fonts-kristi':
  s='Ledigt, handskriftslikt typsnitt med tuschpennans uttryck'
  l=wrap('Kristi är ett fritt TrueType-typsnitt formgivet av Birgit Pulk. Det är ett ledigt, kursivt handskriftstypsnitt inspirerat av äldre kanslitypsnitt. Det efterliknar skrift med tuschpenna.')
  note='Distinguish free font and handwritten style.'
 elif n=='fonts-league-mono':
  s='Monospatierat typsnitt inspirerat av andra typsnitt'
  l=wrap('Det här är ett slags blandning inspirerad av vackra former i Fira Mono, Libertinus Mono och Courier.')
  note='Clarify monospaced design.'
 elif n=='fonts-monoid-tight':
  s='Fritt kodtypsnitt med bitmappslik skärpa och tät teckenbredd'
  l=wrap('Monoid kan anpassas och är optimerat för programmering med bitmappslik skärpa vid 12 px/9 pt även på skärmar med låg upplösning.')+'\n .\n'+wrap('Monoid är halvkomprimerat och har tydligt åtskiljbara glyfer med korta upp- och nedstaplar, stora öppningar samt extra stora operatorer och skiljetecken.')+'\n .\n'+wrap('Det finns i normal, fet, lutande och retina-anpassad stil med fler än 750 latinska och grekiska tecken, kyrilliska tecken, ligaturer, alternativa glyfer och Powerline-glyfer.')+'\n .\n'+wrap('Detta paket innehåller varianten med tät teckenbredd.')
  note='Correct glyph descriptions and tracking terminology.'
 if n=='python3-phx-class-registry':
  l=l.replace('utifrån konfigurerbara nycklar','\n    utifrån konfigurerbara nycklar').replace('så att register kan utökas med tredjepartsbibliotek','\n    så att register kan utökas med tredjepartsbibliotek')
 if n=='python3-pylev':
  l=l.replace('Baserad på kodexemplen','\n Baserad på kodexemplen')
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-028.json',rows)
write('DDTP-ubuntu-proposals-028.json',proposals)
write('DDTP-ubuntu-equivalent-028.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
