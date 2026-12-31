#!/usr/bin/env python3
"""Compare the next signed-source-matched Swedish drafts."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
NOTES = {
    'python3-cpuset': 'Clarify CPU sets and the cset command.',
    'python3-itemadapter': 'Restore the supported-type list and translate wrapper naturally.',
    'python3-itemloaders': 'Clarify extraction and parsing rules.',
    'python3-munch': 'Use fork terminology and natural Swedish grammar.',
    'python3-plac': 'Distinguish a wrapper from a shell and clarify declarative parsing.',
    'python3-pylsp-rope': 'Restore individual code actions.',
    'python3-pywayland': 'Clarify the Python wrapper and CFFI interface.',
    'python3-requests-ratelimiter': 'Use rate-limiting terminology.',
    'python3-subversion': 'Correct the library name and Python spelling.',
    'python3-willow': 'Clarify image operations and library integration.',
    'fonts-klee': 'Correct font terminology and restore font list.',
    'fonts-manrope': 'Correct grammatical agreement.',
    'fonts-nanum-extra': 'Clarify font weights and hinting.',
    'libjson-rpc-perl': 'Translate stateless and clarify networked applications.',
    'libjson-simple-java': 'Correct agreement and JSON terminology.',
    'pcb-rnd-auto': 'Translate automatic routing and placement.',
    'pcb-rnd-cloud': 'Preserve the footprint access plugin meaning.',
    'pcb-rnd-export-sim': 'Clarify export formats for simulation.',
    'pcb-rnd-io-standard': 'Clarify non-native board and footprint formats.',
}

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-018.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        if n not in NOTES:
            r.update(comparison='equivalent', comparison_note='Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n == 'python3-cpuset':
            s = 'Hantering av CPU-mängder med högnivåfunktioner (Python 3)'
            l = (wrap('Cpuset är ett Python-program som förenklar användningen av CPU-mängder i Linux-kärnan. Kommandot cset låter dig hantera systemets CPU-mängder och tillhandahåller högnivåfunktioner, exempelvis för att konfigurera och styra grundläggande CPU-isolering.')+'\n .\n Detta paket innehåller Python 3.x-modulerna.')
        elif n == 'python3-itemadapter':
            s = 'Gemensamt gränssnitt för databehållare'
            l = (wrap('Klassen ItemAdapter omsluter databehållarobjekt och ger ett gemensamt gränssnitt för att hantera objekt av olika typer på ett enhetligt sätt, oavsett deras underliggande implementation.')+'\n .\n Typer som för närvarande stöds är:\n'
                 +'  * dict\n  * scrapy.item.Item\n  * dataclass-baserade klasser\n  * attrs-baserade klasser')
        elif n == 'python3-itemloaders':
            s = 'Bibliotek med ett praktiskt API för att fylla objekt med XPath och CSS'
            l = l.replace('Det är praktiskt att extrahera data från webbsidor, eftersom det stöder', 'Det kan extrahera data från webbsidor och stöder')
            l = l.replace('casting- och\n parsningsregler','regler för typkonvertering och tolkning')
        elif n == 'python3-munch':
            s = 'Ordbok med punktnotation liknande JavaScript-objekt (Python 3.x)'
            l = l.replace("David Schoonover's", 'David Schoonovers').replace('förberett för Python','anpassat för Python')
        elif n == 'python3-plac':
            s = 'Parser för kommandoradsargument'
            l = (wrap('Tekniskt sett är plac en enkel omslutning av argparse som döljer mycket av dess komplexitet genom ett deklarativt gränssnitt. Argumentparsern härleds i stället för att skrivas imperativt.')+'\n .\n'
                 +wrap('plac riktar sig särskilt till oerfarna användare, programmerare, systemadministratörer, forskare och andra som skriver tillfälliga skript för eget bruk. Kommandoradsgränssnittet kan skalas upp förvånansvärt långt även utan att använda underliggande argparse.'))
        elif n == 'python3-pylsp-rope':
            l = (' Detta tillägg ger python-lsp-server följande funktioner:\n'
                 +'  - extrahera metod (codeAction)\n  - extrahera variabel (codeAction)\n'
                 +'  - infoga metod, variabel eller parameter (codeAction)\n'
                 +'  - använd funktion (codeAction)\n  - omvandla metod till metodobjekt (codeAction)\n'
                 +'  - omvandla lokal variabel till fält (codeAction)\n'
                 +'  - ordna importer (codeAction)\n  - inför parameter (codeAction)')
        elif n == 'python3-pywayland':
            l = wrap('PyWayland omsluter libwayland-biblioteket och använder CFFI för att ge åtkomst till anrop i Wayland-biblioteket. Det är skrivet helt i Python.')
        elif n == 'python3-requests-ratelimiter':
            s = 'Enkel taktsbegränsning för requests i Python (Python 3)'
            l = wrap('En enkel omslutning av pyrate-limiter v2 som ger smidig integration med biblioteket requests.')
        elif n == 'python3-subversion':
            s = 'Python 3-bindningar för Apache Subversion'
            l = l.replace('libsvn, Apache\n Subversion-biblioteken','libsvn, biblioteken för Apache\n Subversion')
            l = l.replace('Python3-skript','Python 3-skript')
        elif n == 'python3-willow':
            l = l.replace('ansikts- och funktionsdetektering','detektering av ansikten och bildegenskaper')
        elif n == 'fonts-klee':
            s = 'Handskriftsliknande typsnitt för brödtext'
            l = (wrap('Klee är ett handskriftsliknande typsnitt inspirerat av penna och blyertspenna. Den diskreta, eleganta utformningen skiljer det från traditionella skrivstils- och lärobokstypsnitt. Det passar för brödtext.')+'\n .\n'
                 +' Detta paket innehåller två typsnitt:\n  - Klee One Regular\n  - Klee One SemiBold\n .\n'
                 +' För mer information, se https://fontworks.co.jp/fontsearch/KleePro-M/')
        elif n == 'fonts-manrope':
            s = 'Modernt geometriskt linjärt typsnitt'
            l = wrap('Det här är en modern familj av linjära typsnitt med öppen källkod. Den utformades av Mikhail Sharanda 2018–2019.')
        elif n == 'fonts-nanum-extra':
            l = l.replace('De här teckensnitt fungerar','De här typsnitten fungerar')
            l = l.replace('extra fetstil och lättstil','extra feta och tunna varianter')
        elif n == 'libjson-rpc-perl':
            s = 'Perl-implementation av JSON-RPC 2.0 och 1.1'
            l = l.replace('ett stateless och lättviktigt','ett tillståndslöst och lättviktigt')
            l = l.replace('inter-networking-applikationer','nätverksapplikationer')
        elif n == 'libjson-simple-java':
            l = l.replace('helt kompatibelt','helt kompatibel').replace('så enkelt och\n effektivt','så enkel och\n effektiv')
        elif n == 'pcb-rnd-auto':
            s = 'Automatisk spårdragning och komponentplacering'
            l = wrap('Funktionsinsticksmoduler för automatisk komponentplacering och spårdragning.')
        elif n == 'pcb-rnd-cloud':
            s = 'Insticksmoduler för nätverksåtkomst'
            l = wrap('En insticksmodul för åtkomst till komponentfotavtryck i molnet som integrerar edakrill och gedasymbols.org.')
        elif n == 'pcb-rnd-export-sim':
            s = 'Insticksmoduler för export till simulatorer'
            l = wrap('Exporterar kortet i format som kan användas för simulering, exempelvis openems.')
        elif n == 'pcb-rnd-io-standard':
            s = 'Vanliga externa filformat för kretskort och komponentfotavtryck'
            l = wrap('Insticksmoduler för tEDAx-formatet för komponentfotavtryck och gEDA/PCB-filformaten för fotavtryck och kort.')
        if n in {'python3-itemloaders','python3-munch','python3-requests-ratelimiter',
                 'python3-subversion','python3-willow','fonts-nanum-extra','libjson-rpc-perl','libjson-simple-java'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        assert (s, l) != (r['candidate_short'], r['candidate_long']), n
        r.update(comparison='needs_correction', comparison_note=NOTES[n])
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=NOTES[n]))
    write('DDTP-ubuntu-comparisons-018.json', rows)
    write('DDTP-ubuntu-proposals-018.json', proposals)
    write('DDTP-ubuntu-equivalent-018.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
