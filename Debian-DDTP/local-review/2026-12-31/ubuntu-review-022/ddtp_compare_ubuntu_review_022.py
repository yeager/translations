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
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-022.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        note = None
        if n == 'fonts-myanmar':
            r.update(comparison='held', comparison_note='Source has ambiguous Unicode and ICU statements requiring clarification.')
            continue
        if n == 'gnome-pie':
            s = 'Visuell programstartare för GNOME'
            l = l.replace('radiellt visuellt programstartprogram','radiell visuell programstartare')
            note = 'Clarify the radial launcher.'
        elif n == 'python3-absl':
            s = 'Gemensamma Python-bibliotek från Abseil'
            l = (wrap('En samling Python-bibliotek för att bygga Python-program. Koden kommer från Googles egen kodbas och har testats utförligt och använts i produktion.')+'\n .\n Funktionerna omfattar:\n .\n'
                 +'  * Enkel programstart\n .\n  * Distribuerat system för\n'
                 +'    kommandoradsflaggor\n .\n  * Anpassningsbar loggningsmodul\n'
                 +'    med ytterligare funktioner\n .\n  * Testverktyg')
            note = 'Preserve the feature list and paragraph structure.'
        elif n == 'python3-actdiag':
            s = 'Skapa bilder av aktivitetsdiagram från specifikationstext'
            l = wrap('Skapa aktivitetsdiagram från text i en syntax som liknar DOT, med stöd för nodetiketter på flera språk. Endast UTF-8 stöds. Diagrammen kan bäddas in i Sphinx med python3-sphinxcontrib-actdiag.')
            note = 'Preserve DOT and clarify Sphinx integration.'
        elif n == 'python3-dbusmock':
            l = l.replace('Mockobjekt','Simulerade objekt').replace('mockern','simuleringsprogrammet').replace('mocken','simuleringen')
            l = l.replace('Du har bara inte bekvämligheten med\n D-Bus launch API på det sättet.','Då kan du dock inte använda det bekväma D-Bus launch-API:et.')
            note = 'Clarify simulated objects and the launch API limitation.'
        elif n == 'python3-dendropy':
            s = 'DendroPy, bibliotek för fylogenetiska beräkningar (Python 3)'
            l = l.replace('manipulation av','bearbetning av').replace('en rad format','en rad format')
            note = 'Correct agreement and technical wording.'
        elif n == 'python3-diskcache':
            l = (wrap('DiskCache är ett cachebibliotek som lagrar data beständigt i filer på disk och är skrivet helt i Python. Funktionerna omfattar')+'\n .\n'
                 +'  - Django-kompatibelt API\n  - Tråd- och processäkerhet\n'
                 +'  - Flera principer för att kasta ut poster, däribland LRU och LFU\n'
                 +'  - Metadatataggar för nycklar och stöd för att kasta ut poster')
            note = 'Restore the feature list and clarify eviction policies.'
        elif n == 'python3-dunamai':
            l = l.replace('per-commit-byggnader','byggen per incheckning').replace('nattliga\n eller byggen','nattliga byggen\n eller byggen')
            note = 'Clarify nightly and per-commit builds.'
        elif n == 'python3-fann2':
            l = l.replace('ett gratis öppen källkodsbibliotek','ett fritt bibliotek med öppen källkod')
            note = 'Correct open-source library grammar.'
        elif n == 'python3-frozendict':
            l = l.replace('ett oföränderligt skal runt ordböcker','en oföränderlig omslutning av ordböcker')
            l = l.replace('en direkt ersättning','en direkt ersättning')
            note = 'Use wrapper terminology without implying a shell.'
        elif n == 'python3-inotify':
            l = wrap('Linux-kärnans inotify-funktioner gör det möjligt att registrera en eller flera kataloger för övervakning och vänta blockerande på händelsemeddelanden. Biblioteket fungerar som en generator. Genom att iterera över det får du en händelse i taget, och mellan händelserna blockeras anropet.')
            note = 'Clarify blocking between notification events.'
        elif n == 'python3-mercantile':
            l = wrap('Modulen mercantile tillhandahåller ul(xtile, ytile, zoom) och bounds(xtile, ytile, zoom), som returnerar det övre vänstra hörnet respektive gränserna i longitud och latitud för XYZ-kartplattor. Funktionen xy(lng, lat) returnerar sfäriska Mercator-koordinater x och y. Funktionen tile(lng, lat, zoom) returnerar kartplattan som innehåller en given punkt. Funktionerna quadkey(xtile, ytile, zoom) och quadkey_to_tile(quadkey) omvandlar mellan quadkey- och kartplattskoordinater.')
            note = 'Preserve function names and clarify coordinate conversion.'
        elif n == 'python3-ollama':
            l = l.replace('sökning och generering av text','frågor och textgenerering').replace('prompt-hantering','hantering av promptar')
            note = 'Clarify API operations and prompt handling.'
        elif n == 'python3-parameterized':
            l = l.replace('Den parametriserade modulen','Modulen parameterized')
            note = 'Preserve the module name.'
        elif n == 'python3-pyrate-limiter':
            s = 'Begränsning av förfrågningstakt med läckande hink-algoritmen'
            l = l.replace('skapa undantag','kasta undantag').replace('beständig spårning','beständig spårning')
            note = 'Clarify rate limiting and exceptions.'
        elif n == 'python3-rq':
            l = l.replace('med arbetare','med arbetsprocesser').replace('dess webbstack','dess webbstack')
            l = l.replace('din webbstack','din webbmiljö')
            note = 'Clarify background workers and web integration.'
        if note is None or (s, l) == (r['candidate_short'], r['candidate_long']):
            r.update(comparison='equivalent', comparison_note=note or 'Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n not in {'python3-absl','python3-diskcache'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        r.update(comparison='needs_correction', comparison_note=note)
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=note))
    write('DDTP-ubuntu-comparisons-022.json', rows)
    write('DDTP-ubuntu-proposals-022.json', proposals)
    write('DDTP-ubuntu-equivalent-022.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
