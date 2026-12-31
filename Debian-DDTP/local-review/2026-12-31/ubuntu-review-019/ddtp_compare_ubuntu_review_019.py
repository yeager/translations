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
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-019.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        note = None
        if n == 'python3-apkinspector':
            s = 'Verktyg för att analysera Android APK-filer'
            l = l.replace('apkInspector','APKInspector').replace('Denna oberoende','Detta oberoende')
            note = 'Correct product capitalization and grammatical agreement.'
        elif n == 'python3-banal':
            s = 'Gemensamma småfunktioner för Python'
            l = (wrap('Banal är en gemensam hjälparmodul med små Python-funktioner som hanterar osäkerhet om typer, exempelvis om ett objekt är en lista.')+'\n .\n Funktioner:\n .\n'
                 +'  * is_listish: kontrollera om något liknar en lista\n'
                 +'  * is_mapping: kontrollera om ett objekt liknar en ordbok\n'
                 +'  * ensure_list: säkerställ att argumentet är en lista eller gör\n'
                 +'    om det till en lista med ett element\n'
                 +'  * clean_dict: ta rekursivt bort null-värden från en ordbok\n'
                 +'  * decode_path: avkoda ett sökvägsnamn till Unicode\n'
                 +'  * hash_data: skapa en SHA1-hash från en ordbok med rimliga objekt')
            note = 'Restore function list and clarify type uncertainty.'
        elif n == 'python3-debmutate':
            s = 'Formatbevarande hantering av Debian-kontrollfiler i Python'
            l = l.replace('Debmutate','Debmutate').replace('Debian-paket','Debianpaket')
            note = 'Use natural wording for format preservation.'
        elif n == 'python3-demjson':
            l = l.replace('ett enklare substitut för XML','ett enklare alternativ till XML')
            note = 'Clarify the comparison with XML.'
        elif n == 'python3-hy':
            s = 'Lisp-baserat gränssnitt till Python 3 (S-uttryck)'
            l = l.replace('Python Abstract Syntax Tree','Pythons abstrakta syntaxträd')
            note = 'Use established syntax-tree terminology.'
        elif n == 'python3-mutf8':
            l = l.replace('rena ren-python- samt C-kodare','kodare i ren Python samt i C')
            l = l.replace('enkla ren-python- samt C-kodare och avkodare','enkla kodare och avkodare i ren Python samt i C')
            note = 'Clarify the implementation languages.'
        elif n == 'python3-py-zipkin':
            l = l.replace('kontextmanager/dekorator','kontexthanterare och dekorator').replace('Python-applikationer','Python-program')
            note = 'Use Swedish context manager terminology.'
        elif n == 'python3-pyfiglet':
            l = l.replace('objektorienterat drivrutinsbibliotek','objektorienterat biblioteksgränssnitt')
            note = 'Clarify the library interface.'
        elif n == 'python3-pygal':
            s = 'Python 3-bibliotek för SVG-diagram'
            l = (' Ett dynamiskt och lättanvänt SVG-diagrambibliotek med följande diagramtyper:\n'
                 +'  * Stapeldiagram\n  * Linjediagram\n  * XY-diagram\n  * Cirkeldiagram\n'
                 +'  * Radardiagram\n  * Lådagram\n  * Punktdiagram\n  * Pyramiddiagram\n'
                 +'  * Trattdiagram\n  * Mätardiagram\n  * Världskartdiagram\n  * Landsdiagram')
            note = 'Restore separate chart types.'
        elif n == 'python3-pylsp-mypy':
            l = l.replace('ett plugin','en insticksmodul')
            note = 'Correct plugin agreement.'
        elif n == 'python3-sphinxcontrib.qthelp':
            s = 'Sphinx-tillägg som skapar Qt Help-dokument'
            l = wrap('Modulen innehåller en Sphinx-byggare som skapar stödfiler för Qt Help-samlingar. Qt-samlingsgeneratorn kan sedan kompilera dem.')
            note = 'Clarify Qt Help collection files.'
        elif n == 'python3-spinners':
            s = 'Bibliotek med animerade terminalindikatorer för Python 3'
            l = wrap('Detta är en Python-port av Node-biblioteket cli-spinners med över 60 animerade indikatorer för terminalen (https://github.com/sindresorhus/cli-spinners).')
            note = 'Clarify terminal spinner terminology.'
        elif n == 'python3-terminaltables3':
            l = (wrap('Skapa enkelt tabeller i terminal- och konsolprogram från en lista med listor av strängar.')+'\n .\n'
                 +wrap('Stöd finns för flerradiga rader, tabelltitlar, POSIX och Windows. Breda CJK-tecken (kinesiska, japanska och koreanska) visas korrekt och arabiska och hebreiska höger-till-vänster-tecken justeras korrekt. Textjustering och marginaljustering stöds. Färgad text stöds via colorclass, colorama, termcolor eller vanliga ANSI-eskapekoder.'))
            note = 'Clarify text alignment and supported formats.'
        elif n == 'fonts-babelstone-han':
            l = l.replace('konverterade till Unicode-mappningar','som har konverterats till Unicode-mappningar')
            note = 'Clarify Unicode mappings.'
        elif n == 'fonts-cabinsketch':
            l = l.replace('skissfonter','skisstypsnitt').replace('två typsnitt, Regular och Bold','två vikter, Regular och Bold')
            note = 'Use Swedish font terminology and preserve weights.'
        elif n == 'fonts-dseg':
            s = 'Originaltypsnitt för 7- och 14-segmentsdisplayer'
            l = l.replace('en gratis typsnittsfamilj','en fritt tillgänglig typsnittsfamilj').replace('romerska bokstäver','latinska bokstäver')
            note = 'Clarify segment display fonts.'
        elif n == 'fonts-gnutypewriter':
            l = l.replace('grundläggande latinska','grundläggande latinska tecken').replace('Delvis språkstöd: Centraleuropeiska','Delvis språkstöd: centraleuropeiska språk')
            note = 'Clarify language coverage.'
        if note is None:
            r.update(comparison='equivalent', comparison_note='Source meaning preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n not in {'python3-banal','python3-pygal','python3-terminaltables3'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        if (s, l) == (r['candidate_short'], r['candidate_long']):
            r.update(comparison='equivalent', comparison_note=note)
            equivalent.append(dict(r, language_checked=True, review_note=note))
            continue
        r.update(comparison='needs_correction', comparison_note=note)
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=note))
    write('DDTP-ubuntu-comparisons-019.json', rows)
    write('DDTP-ubuntu-proposals-019.json', proposals)
    write('DDTP-ubuntu-equivalent-019.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
