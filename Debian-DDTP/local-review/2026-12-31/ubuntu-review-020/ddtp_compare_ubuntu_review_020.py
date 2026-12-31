#!/usr/bin/env python3
"""Compare the next signed-source-matched Swedish drafts."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-020.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        note = None
        if n == 'python3-mitogen':
            r.update(comparison='held', comparison_note='Distributed execution description requires scope review.')
            continue
        if n == 'fonts-humor-sans':
            l = wrap('Det här TrueType-typsnittet har en stil som liknar den i den populära webbserien xkcd (http://xkcd.com).')
            note = 'Correct agreement and typeface wording.'
        elif n == 'fonts-ocr-a':
            l = wrap('Typsnittet utvecklades av American National Standards Institute (ANSI) för att kunna läsas av 1960-talets datorer. OCR-A används fortfarande kommersiellt i betalningsavier så att företag som behandlar inbetalningar kan fastställa kontonummer och belopp på en faktura. En platslicens för OCR-A är mycket dyr, vilket ledde till att det här fria typsnittet skapades.')
            note = 'Clarify the payment processing context and site license.'
        elif n == 'gnome-podcasts':
            l = l.replace('Poddsändningar kan spela upp','Podcasts kan spela upp').replace('Soundcloud','SoundCloud')
            note = 'Preserve the application name as the playback subject.'
        elif n == 'python3-bayespy':
            s = 'Verktyg för variationell bayesiansk inferens i Python'
            note = 'Use the standard adjective for variational inference.'
        elif n == 'python3-beancount':
            s = 'Dubbel bokföring från textfiler – Python-modul'
            l = (wrap('Ett språk för dubbel bokföring där du kan definiera finansiella transaktionsposter i en textfil, läsa in dem i minnet och skapa olika rapporter. Det tillhandahåller även ett webbgränssnitt.')+'\n .\n'
                 +' Följande funktioner kräver ytterligare beroenden:\n'
                 +'  - Beancount Web [python3-bottle]\n  - OFX-import [python3-bs4]\n'
                 +'  - Uppladdning till Google Sheets [python3-googleapi\n    python3-google-auth-oauthlib]\n'
                 +'  - Import av externa priser [python3-requests]\n .\n'
                 +wrap('Detta paket innehåller de underliggande Python-modulerna för beancount, så att du kan skriva egna skript för att hantera huvudboksfiler.'))
            note = 'Restore the dependency list and clarify the bookkeeping language.'
        elif n == 'python3-gmsh':
            s = 'Generator för tredimensionella finita elementnät – Python 3-gränssnitt'
            l = l.replace('3D-generator för finita element','generator för tredimensionella finita elementnät').replace('Python 3-wrapper','Python 3-gränssnitt')
            note = 'Distinguish mesh generation from the Python interface.'
        elif n == 'python3-lensfun':
            l = (wrap('Lensfun är en databas med öppen källkod över fotografiska objektiv och deras egenskaper. Den innehåller tre typer av objekt:')+'\n'
                 +'  * Fattningar\n  * Kameror\n  * Objektiv\n .\n'
                 +wrap('Den används i fotoprogram för att korrigera olika avvikelser:')+'\n'
                 +'  * Distorsion\n  * Transversella (laterala) kromatiska aberrationer\n'
                 +'  * Vinjettering\n  * Objektivets färgbidrag, exempelvis gul- eller blåstick\n .\n'
                 +wrap('Det går att läsa och söka efter specifika objekt i databasen.')+'\n .\n'
                 +' Detta paket innehåller Python 3-modulen ”lensfun”.')
            note = 'Restore both lists and clarify optical corrections.'
        elif n == 'python3-metakernel':
            l = l.replace('centrala magiska funktioner','centrala magic-funktioner')
            note = 'Preserve the Jupyter term magic.'
        elif n == 'python3-pytest-timeout':
            s = 'Pytest-insticksmodul för att avbryta hängande tester – Python 3.X'
            l = l.replace('ett plugin','en insticksmodul').replace('under en kontinuerlig integrationsserver','på en server för kontinuerlig integrering').replace('nedmontering','teardown-körning').replace('timeout-metoderna','tidsgränsmetoderna').replace('pypy','PyPy')
            note = 'Correct plugin terminology and preserve test teardown semantics.'
        elif n == 'python3-sqlalchemy-utc':
            l = l.replace('UTC-offset','UTC-offseten').replace('hos leverantörer','för databaser')
            note = 'Clarify database support and UTC offsets.'
        elif n == 'python3-webtest':
            s = 'Verktyg för att testa WSGI-program'
            l = l.replace('Det kan vara vilken applikation som helst','Det kan vara vilket program som helst')
            note = 'Correct agreement and clarify the test interface.'
        elif n == 'fonts-beteckna':
            s = 'Geometriskt TrueType-typsnitt utan seriffer i stil med Futura'
            l = l.replace('Det här paketet innehåller ett','Det här paketet innehåller ett')
            note = 'Correct the short description and typeface terminology.'
        elif n == 'fonts-blankenburg':
            l = l.replace('Det stöder','Typsnittet stöder')
            note = 'Clarify the antecedent in the font description.'
        elif n == 'fonts-bwht':
            l = (' Paketet innehåller sex typsnitt som användes i en kampanj med berättelser\n om öppen källkod från Red Hat:\n'
                 +'  - Because we build\n  - Because we create\n  - Because we connect\n'
                 +'  - Because we mentor\n  - Because we learn\n  - Because we organize')
            note = 'Restore the six font names.'
        elif n == 'fonts-naver-d2coding':
            l = (wrap('Det här paketet innehåller D2Coding, en koreansk typsnittsfamilj med fast teckenbredd.')+'\n .\n'
                 +wrap('Typsnittet är utformat för programmering och bygger på Nanum BarunGothic. De koreanska tecknen är exakt dubbelt så breda som de smala tecknen. Bokstävernas, siffrornas och symbolernas former är tydligare.'))
            note = 'Clarify the dual character widths.'
        if note is None or (s, l) == (r['candidate_short'], r['candidate_long']):
            r.update(comparison='equivalent', comparison_note=note or 'Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n in {'fonts-ocr-a','gnome-podcasts','python3-bayespy','python3-gmsh','python3-metakernel','python3-pytest-timeout','python3-sqlalchemy-utc','python3-webtest','fonts-beteckna','fonts-blankenburg'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        r.update(comparison='needs_correction', comparison_note=note)
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=note))
    write('DDTP-ubuntu-comparisons-020.json', rows)
    write('DDTP-ubuntu-proposals-020.json', proposals)
    write('DDTP-ubuntu-equivalent-020.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
