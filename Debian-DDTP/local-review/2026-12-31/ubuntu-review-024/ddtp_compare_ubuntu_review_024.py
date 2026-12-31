#!/usr/bin/env python3
"""Compare selected Ubuntu drafts against Debian source descriptions."""
import json, textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

root = Path(__file__).resolve().parent
def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)
def write(name, rows):
    (root / name).write_text(json.dumps(rows, ensure_ascii=False, indent=2)+'\n')
rows=json.loads((root/'DDTP-ubuntu-review-selection-024.json').read_text())
proposals, equivalent = [], []
for r in rows:
    n=r['package']
    s,l=r['candidate_short'],r['candidate_long']
    note=None
    if n=='python3-py3exiv2':
        s='Python-bindning till biblioteket exiv2 (Python 3)'
        l=wrap('Detta är en Python 3-bindning till exiv2, C++-biblioteket för hantering av bildmetadata i EXIF-, IPTC- och XMP-format. Modulen låter skript läsa och skriva metadata (EXIF, IPTC, XMP, miniatyrbilder) som är inbäddade i bildfiler (JPEG, TIFF, …).')
        note='Clarify binding and metadata formats.'
    elif n=='python3-pybigwig':
        l=l.replace('genombrowser','genombläddrare').replace('summan av kvadratvärden','summan av värdenas kvadrater').replace('intervall-värde-associationer','kopplingar mellan intervall och värden').replace('det genomsnittliga\n intervallets storlek','den genomsnittliga intervallstorleken').replace('När en bigWig-fil frågas efter en sammanfattande statistik','När sammanfattande statistik begärs från en bigWig-fil').replace('de största facken','de största intervallen')
        note='Clarify genome browser, interval and summary statistics terminology.'
    elif n=='python3-pylsp-isort':
        s='isort-tillägg för Python Language Server'
        l=wrap('Detta paket innehåller ett tillägg för isort, som sorterar importer i redigerare med stöd för Python Language Server.')
        note='Clarify import sorting and preserve project spelling.'
    elif n=='python3-pyswarms':
        s='Forskningsverktyg för partikelsvärmsoptimering i Python'
        l=wrap('PySwarms är ett utbyggbart forskningsverktyg för partikelsvärmsoptimering (PSO) i Python.')+'\n .\n'+wrap('Det är avsett för forskare, praktiker och studenter inom svärmintelligens som föredrar ett deklarativt högnivågränssnitt för att tillämpa PSO på sina problem. PySwarms möjliggör grundläggande optimering med PSO och arbete med svärmoptimeringar.')+'\n .\n Funktioner:\n  * Högnivåmodul för partikelsvärmsoptimering\n  * Inbyggda målfunktioner för att testa optimeringsalgoritmer\n  * Verktyg för att plotta kostnadshistorik och partikelrörelser\n  * Verktyg för hyperparametersökning för att optimera svärmens beteende\n .\n Detta paket innehåller Python 3.x-versionen av PySwarms.'
        note='Restore particle swarm terminology and feature list.'
    elif n=='python3-pytest-rerunfailures':
        s='pytest-tillägg för att köra om tester som misslyckas tillfälligt'
        l=wrap('pytest-rerunfailures är ett tillägg för pytest som kör om tester för att eliminera tillfälliga testfel.')
        note='Clarify intermittent test failures.'
    elif n=='python3-quantities':
        l=wrap('Quantities hanterar aritmetik och omvandlingar av fysikaliska storheter, som har ett mätetal, en dimension som anges med olika enheter och eventuellt en osäkerhet. Quantities bygger på numpy-biblioteket och är utformat för att fungera med numpys universella funktioner (ufuncs), varav många redan stöds.')
        note='Clarify physical quantities and numpy ufuncs.'
    elif n=='python3-retry':
        l=' Dekorator (eller funktion) som kör om kod vid fel med följande egenskaper:\n .\n  - Inga externa beroenden (endast standardbiblioteket)\n  - Bevarade funktionssignaturer (pip install decorator)\n  - Ursprunglig anropsspårning, enkel att felsöka'
        note='Restore list structure and distinguish traceback from code.'
    elif n=='python3-standard-asynchat':
        s='asynchat från Pythons standardbibliotek (Python 3)'
        l=wrap('asynchat var en del av Pythons standardbibliotek men har tagits bort från Python. Se PEP 594.')
        note='Translate standard library and clarify removal.'
    elif n=='python3-trollimage':
        s='Bildbibliotek för Pytroll'
        l=wrap('Trollimage är en samling moduler som hjälper till med grundläggande bildhantering i Pytroll-paket. Det tillhandahåller moduler för enkel hantering av bilder, färgrymder och färgkartor.')
        note='Clarify project name and image library.'
    elif n=='fonts-bebas-neue':
        s='Platt, rundat typsnitt formgivet av Ryoichi Tsunekawa'
        note='Correct grammatical agreement.'
    elif n=='fonts-dejima-mincho':
        l=wrap('Dejima Mincho är ett japanskt TrueType Mincho-teckensnitt.')+'\n .\n'+wrap('Kanji-delen baseras på "Tsukiji 3gou" och kana på "Tsukiji 4gou". Dessa är kända som "Tsukiji-tai"-typsnitt från Meijiperioden. De gamla typsnitten tillhör redan allmän egendom.')
        note='Correct agreement and clarify the historical typefaces.'
    elif n=='fonts-johnsmith-induni':
        s='OTF-typsnitt med en fullständig uppsättning romerska tecken'
        l=wrap('Det här paketet innehåller OpenType-typsnitt med en fullständig uppsättning romerska tecken som används av indologer.')+'\n .\n Följande typsnitt ingår:\n'+'\n'.join('  '+x for x in [
        '1. Induni-C – bygger på URW++:s imitation av Courier',
        '2. Induni-H – bygger på URW++:s imitation av Helvetica',
        '3. Induni-N – bygger på URW++:s imitation av New Century Schoolbook',
        '4. Induni-P – bygger på URW++:s imitation av Palatino',
        '5. Induni-T – bygger på URW++:s imitation av Times'])
        note='Correct agreement and restore font list.'
    elif n=='fonts-junction':
        s='Humanistiskt sansseriftypsnitt'
        l=l.replace('open source-projektet','projektet med öppen källkod').replace('sans-serif-typsnitt','sansseriftypsnitt').replace('Det är designat','Det är formgivet')
        note='Correct typeface terminology and Swedish phrasing.'
    elif n=='fonts-oflb-euterpe':
        s='Typsnitt med musiknoteringstecken i Unicode'
        note='Clarify Unicode musical symbols.'
    elif n=='fonts-uniol':
        s='Typsnitt för skriften Ol Chiki/Ol Chemetʼ'
        l=l.replace('Ol Chiki/Ol Chemetʼ-skriften','skriften Ol Chiki/Ol Chemetʼ').replace('santalispråket','santali')
        note='Preserve script names and clarify language name.'
    elif n=='python3-beartype':
        s='Outhärdligt snabb typkontroll vid körning i ren Python'
        l=wrap('Beartype är en PEP-kompatibel typkontroll för tredje generationen med öppen källkod, skriven i ren Python. Den kombinerar dynamisk och statisk typkontroll i nära realtid och betonar effektivitet, användbarhet, ogrundad påhittad jargong och spännande ordlekar.')+'\n .\n'+wrap('Beartype för in nollkostnadsabstraktioner inspirerade av Rust och C++ i den laglösa världen av dynamiskt typad Python genom att kontrollera funktioners och metoders typsäkerhet mot typtips som standardiserats av Python-gemenskapen. Kontrollen tar i värsta fall icke-amorterad tid med en försumbar konstantfaktor.')
        note='Clarify hybrid type checking and preserve the source’s playful tone.'
    if n in ('python3-pybigwig', 'fonts-junction'):
        l='\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
    if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
        r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
        equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
    else:
        r.update(comparison='needs_correction',comparison_note=note)
        proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-024.json',rows)
write('DDTP-ubuntu-proposals-024.json',proposals)
write('DDTP-ubuntu-equivalent-024.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
