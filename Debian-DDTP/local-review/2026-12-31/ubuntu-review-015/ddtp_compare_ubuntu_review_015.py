#!/usr/bin/env python3
"""Compare ordinary software descriptions against their English sources."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
FIX = {
    'python3-minidb': 'Use a natural Swedish short description.',
    'python3-vcr': 'Preserve the list of supported HTTP libraries.',
    'fonts-breip': 'Correct singular typeface and package grammar.',
    'fonts-isabella': 'Correct grammatical agreement and preserve font coverage.',
    'python3-folium': 'Use the established Jupyter Notebook name.',
    'python3-iso639': 'Restore separate list items and correct grammatical agreement.',
    'python3-manilaclient': 'Clarify backend extensibility and the client package.',
    'python3-open3d': 'Correct open-source library grammar.',
    'python3-releases': 'Restore list boundaries and clarify release categories.',
}
HOLD = {'python3-electrum-aionostr', 'python3-openbabel', 'python3-tsk',
        'python3-flaskext.wtf', 'python3-gattlib'}

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-015.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        if n in HOLD:
            r.update(comparison='held', comparison_note='Outside ordinary software documentation scope.')
            continue
        if n not in FIX:
            r.update(comparison='equivalent', comparison_note='Source meaning and technical names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n == 'python3-minidb':
            s = 'Enkel SQLite 3-baserad lagring för Python-objekt'
        elif n == 'python3-vcr':
            s = 'Spela in och spela upp HTML-interaktioner'
            l = (wrap('vcr.py registrerar alla interaktioner som sker via de HTML-bibliotek som det stöder och skriver dem till platta filer, så kallade kassetter. Standardformatet är YAML. Kassetterna kan sedan spelas upp för snabb, deterministisk och noggrann HTML-testning.')
                 + '\n .\n vcr.py stöder följande Python HTTP-bibliotek:\n'
                 + '  - urllib2 (standardbiblioteket)\n  - urllib3\n  - http.client (Pythons standardbibliotek i Python 3)\n'
                 + '  - Requests\n  - httplib2\n  - Boto (gränssnitt till Amazon Web Services)\n'
                 + "  - Tornados HTTP-klient (Python 3-bibliotek)\n .\n Detta paket innehåller modulerna för Python 3.")
        elif n == 'fonts-breip':
            s = 'Informellt handskriftstypsnitt'
            l = l.replace('Det här paket innehåller ett informellt handskriftsfonter', 'Det här paketet innehåller ett informellt handskriftstypsnitt')
        elif n == 'fonts-isabella':
            s = 'Gratis TrueType-typsnittet Isabella'
            l = l.replace('Den här typsnitt heter Isabella eftersom den är baserad', 'Det här typsnittet heter Isabella eftersom det bygger')
        elif n == 'python3-folium':
            l = l.replace('Jupyter Notebooks', 'Jupyter Notebook')
        elif n == 'python3-iso639':
            l = ('  * En representation av språk som kopplats till varandra enligt ISO 639-1,\n'
                 '    639-2 och 639-3.\n  * Funktion för att ”gissa” vilket språk en okänd kod\n'
                 '    eller ett okänt namn avser.')
        elif n == 'python3-manilaclient':
            l = l.replace('Manila är\n utbyggbart', 'Manila kan byggas ut').replace('flera backends', 'flera bakändar')
            l = l.replace('Manila kan byggas ut för flera bakändar', 'Manila kan byggas ut med flera bakändar')
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        elif n == 'python3-open3d':
            l = l.replace('ett öppen källkodsbibliotek', 'ett bibliotek med öppen källkod')
        elif n == 'python3-releases':
            l = (wrap('Releases är ett Sphinx-tillägg som hjälper dig att underhålla en ändringslogg som fungerar bra med versionshantering och sammanfogning och omvandla den till användbar, lättläst HTML.')
                 + '\n .\n Närmare bestämt\n .\n'
                 + '  * Källformatet (som sparas i ditt Sphinx-träd som dubbelt citerade\n'
                 + '    changelog.rst) är en tidslinje som fungerar bra med versionshantering\n'
                 + '    och bara kräver en post per ändring, även för flera utgåvor.\n'
                 + '  * Utdata är en traditionell ändringslogg med ett avsnitt för varje\n'
                 + '    utgåva. Ärenden som gäller flera utgåvor kopieras automatiskt.\n'
                 + '  * Som standard visas funktions- och supportärenden bara under\n'
                 + '    funktionsutgåvor och fel bara under felrättningsutgåvor. Detta kan\n'
                 + '    ändras för varje enskilt ärende.\n .\n'
                 + ' Detta paket innehåller versionen av biblioteket för Python 3.')
        r.update(comparison='needs_correction', comparison_note=FIX[n])
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=FIX[n]))
    write('DDTP-ubuntu-comparisons-015.json', rows)
    write('DDTP-ubuntu-proposals-015.json', proposals)
    write('DDTP-ubuntu-equivalent-015.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent), 'held', len(HOLD))

if __name__ == '__main__':
    main()
