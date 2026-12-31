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
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-021.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        note = None
        if n == 'python3-asdf-astropy':
            l = wrap('Paketet innehåller insticksmoduler som ger stöd för ASDF-serialisering av astropy-objekt. De aktiveras automatiskt när paketet installeras. ASDF (Advanced Scientific Data Format) är ett föreslaget nytt utbytesformat för vetenskapliga data som främst används av Space Telescope Science Institute (STScI).')
            note = 'Correct agreement and the institute name.'
        elif n == 'python3-calmjs.types':
            l = (wrap('En samling typer, främst undantagsklasser, för calmjs.')+'\n .\n'
                 +wrap('Utvecklare av paket och tillägg som använder verktygskedjan Calmjs kan ange egna deklarationer av ingångspunkter. För att stoppa körningen måste de dock kasta särskilda undantag. Paketet tillhandahåller dessa separat under MIT Expat-licensen för att undvika att utvecklingspaketet binds till kärnpaketet calmjs.'))
            note = 'Clarify entry points, exceptions and package separation.'
        elif n == 'python3-condense-json':
            l = l.replace('JSON-data mer kortfattade','JSON-data mer kortfattade')
            s = 'Python-funktion för att förkorta JSON med ersättningssträngar'
            note = 'Clarify compact representation.'
        elif n == 'python3-nwdiag':
            s = 'Skapa bilder av nätverksdiagram för Python 3'
            l = wrap('Skapa nätverksdiagram från text i en syntax som liknar DOT, med stöd för nodetiketter på flera språk. Endast UTF-8 stöds. Se exemplen och de genererade bilderna.')
            note = 'Preserve the DOT format name and clarify output.'
        elif n == 'python3-octave-kernel':
            l = l.replace('i anteckningsboken som','i Jupyter Notebook som')
            note = 'Preserve the Jupyter Notebook product name.'
        elif n == 'python3-parse':
            parts = r['original_long'].split('\n .\n')
            assert len(parts) == 4
            l = (wrap('Analysera strängar med en specifikation som bygger på syntaxen för Python-funktionen format(). parse() gör det omvända. Exempel:')+'\n .\n'
                 +parts[1]+'\n .\n Sök också efter ett mönster i en sträng:\n .\n'+parts[3])
            # The source contains literal examples. Preserve their spelling and layout.
            note = 'Preserve executable examples and literal output verbatim.'
        elif n == 'python3-pretty-yaml':
            l = (wrap('YAML är lättläst när människor skriver det. PyYAML gör redan ett ganska bra jobb med läsbarheten. pyaml förbättrar den med följande justeringar:')+'\n .\n'
                 +'  - De mest lättlästa representationsalternativen i PyYAML väljs som\n'
                 +'    standard.\n'
                 +'  - Om möjligt ersätts "null"-värden med tomma strängar, som har samma\n'
                 +'    betydelse här och är lättare att redigera.\n'
                 +'  - Ordböcker, mängder, OrderedDict, defaultdict, namedtuple med flera\n'
                 +'    kan representeras och sorteras vid utmatning. OrderedDict och\n'
                 +'    namedtuple behåller sin ordning så att ändringar blir lätta att\n'
                 +'    jämföra och inte beror godtyckligt på Pythons interna detaljer.\n'
                 +'  - Nyare PyYAML-versioner verkar också sortera Python-ordböcker så.\n'
                 +'  - Listobjekt får indrag.\n'
                 +'  - Bytesträngar som inte kan konverteras automatiskt till Unicode\n'
                 +'    ger ett fel eftersom YAML saknar typen "binary bytes".\n'
                 +'  - Läsbara representationsstilar för strängar väljs efter värdet.\n'
                 +'  - Alternativet "force_embed" kan undvika att &id sprids i utdata.\n'
                 +'  - "&id"-ankare får etiketter från de nycklar de hör till.\n'
                 +'  - "string_val_style" gäller endast strängvärden, inte nycklar.\n'
                 +'  - Ett alternativ lägger till tomma rader mellan nycklar på olika\n'
                 +'    djup så att utdata blir lättare att söka i.\n .\n'
                 +' Detta paket installerar Python 3-versionen.')
            note = 'Restore individual YAML options and technical identifiers.'
        elif n == 'python3-pyhcl':
            l = l.replace('kopierades/porterades','kopierades och anpassades').replace('golang-versionen','Go-versionen').replace('golang-parsern','Go-parsern')
            note = 'Use the Go language name and clarify the ported tests.'
        elif n == 'python3-pyorbital':
            s = 'Ban- och astronomiberäkningar i Python'
            note = 'Correct the spelling of astronomical calculations.'
        elif n == 'python3-rangehttpserver':
            l = l.replace('ber servern','begär att servern').replace('begär att servern att','begär att servern').replace('lokala tester','lokal testning')
            note = 'Correct range request wording.'
        elif n == 'fonts-cherrybomb':
            s = 'Dekorativt titelteckensnitt'
            l = wrap('Det här är ett dekorativt typsnitt med bubbliga former för japanska och latinska språk.')
            note = 'Translate the typeface style.'
        elif n == 'fonts-horai-umefont':
            l = (' Umefont är ett japanskt TrueType-typsnitt som består av följande\n typsnitt:\n'
                 +'  * Ume Gothic (Original, O5, C4, C5, S4, S5)\n'
                 +'  * Ume P Gothic (Original, O5, C4, C5, S4, S5)\n'
                 +'  * Ume UI Gothic (Original, O5)\n  * Ume Mincho (Original, S3)\n'
                 +'  * Ume P Mincho (Original, S3)\n  * Ume Hy Gothis')
            note = 'Restore separate font names.'
        elif n == 'fonts-jetbrains-mono-web':
            s = 'Fritt typsnitt med öppen källkod för utvecklare (WOFF2)'
            l = (' JetBrains Mono är ett typsnitt för utvecklare med följande funktioner:\n'
                 +'  - Ökad höjd för bättre läsbarhet\n  - Anpassat för läsning av kod\n'
                 +'  - 139 kodspecifika ligaturer\n  - 145 språk\n'
                 +'  - Sju vikter med motsvarande kursiva varianter\n .\n'
                 +' Det här paketet innehåller webbtypsnitten i WOFF2-format.')
            note = 'Restore features and distinguish weights from fonts.'
        elif n == 'fonts-konatu':
            l = (wrap('Konatu skapades som ett japanskt bitmappstypsnitt för BeOS (ZETA), Be Bitmap Font, och gjordes även tillgängligt som TrueType-typsnitt.')+'\n'
                 +wrap('Du kan se skärmbilder på författarens webbplats.'))
            note = 'Clarify bitmap and TrueType versions.'
        elif n == 'fonts-morisawa-bizud-mincho':
            s = 'Mincho-typsnitt med universell design'
            l = l.replace('ett universellt typsnitt','ett typsnitt med universell design').replace('perfekt för','lämpligt för')
            note = 'Clarify universal design terminology while preserving source claims.'
        if note is None or (s, l) == (r['candidate_short'], r['candidate_long']):
            r.update(comparison='equivalent', comparison_note=note or 'Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n not in {'python3-parse','python3-pretty-yaml','fonts-horai-umefont','fonts-jetbrains-mono-web'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        r.update(comparison='needs_correction', comparison_note=note)
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=note))
    write('DDTP-ubuntu-comparisons-021.json', rows)
    write('DDTP-ubuntu-proposals-021.json', proposals)
    write('DDTP-ubuntu-equivalent-021.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
