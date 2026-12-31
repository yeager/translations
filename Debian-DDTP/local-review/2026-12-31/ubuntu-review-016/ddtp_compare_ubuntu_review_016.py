#!/usr/bin/env python3
"""Compare the next signed-source-matched Swedish drafts."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
NOTES = {
    'python3-vlc': 'Use the standard Swedish order for Python bindings.',
    'python3-wheezy.template': 'Restore the four separate feature items.',
    'fonts-jura': 'Correct typeface agreement and translate pilcrow.',
    'fonts-yanone-kaffeesatz': 'Distinguish font weights from fonts.',
    'gnome-feeds': 'Clarify the interface adapts to small screens.',
    'python3-gguf': 'Use Swedish wording for the command-line interface.',
    'python3-ipyparallel': 'Restore separate command names and descriptions.',
    'python3-matplotlib-venn': 'Clarify area-proportional Venn diagrams.',
    'python3-phpserialize': 'Keep the dumps and loads function names intact.',
    'python3-pycallgraph': 'Use call graphs for function calls.',
    'python3-qt-material': 'Correct stylesheet gender.',
    'python3-svgelements': 'Correct parsing terminology and sentence structure.',
    'python3-typeshed': 'Clarify third-party type annotations.',
    'fonts-adf-tribun': 'Clarify the typeface family and newsprint appearance.',
}

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-016.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        if n not in NOTES:
            r.update(comparison='equivalent', comparison_note='Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n == 'python3-vlc':
            s = 'Python-bindningar för VLC'
        elif n == 'python3-wheezy.template':
            s = 'Lättviktigt mallbibliotek (Python 3-paket)'
            l = (wrap('wheezy.template är ett lättviktigt mallbibliotek skrivet helt i Python 3.')+'\n .\n'
                 +'  * Kompakt och uttrycksfull syntax som minimerar antalet\n'
                 +'    tangenttryckningar när en mall skapas.\n'
                 +'  * Intuitivt och lätt att lära sig. Endast grundläggande kunskaper\n'
                 +'    i Python och HTML krävs.\n'
                 +'  * Undvik upprepning med huvudmallar för arv och direktiv för\n'
                 +'    inkludering och import som möjliggör återanvändning.\n'
                 +'  * Snabb rendering.')
        elif n == 'fonts-jura':
            s = 'Seriflöst typsnitt med skrivmaskinskänsla'
            l = l.replace('Den här typsnitt','Det här typsnittet').replace('bråk och pilk','bråk och stycketecknet')
        elif n == 'fonts-yanone-kaffeesatz':
            s = 'Typsnitt i sex vikter med 1920-talets kafétypografi'
            l = l.replace('de ganska tunna teckensnitten','de ganska tunna varianterna')
        elif n == 'gnome-feeds':
            l = l.replace('ett anpassningsbart','ett anpassningsbart').replace('som är kompatibelt med små skärmar','som anpassas till små skärmar')
        elif n == 'python3-gguf':
            l = l.replace('exponerar det i CLI:t i form av några hjälpprogram','gör det tillgängligt på kommandoraden via några hjälpprogram')
        elif n == 'python3-ipyparallel':
            l = (wrap('ipyparallel är ett Python-paket med kommandoradsskript för att styra kluster för Jupyter. Det är efterföljaren till IPython.parallel.')+'\n .\n'
                 +' ipyparallel innehåller följande kommandoradsskript:\n .\n'
                 +' ipcluster – starta eller stoppa ett kluster\n'
                 +' ipcontroller – starta en schemaläggare\n ipengine – starta en motor\n .\n'
                 +' Detta paket installerar Python 3-biblioteket och kommandoradsskripten.')
        elif n == 'python3-matplotlib-venn':
            s = 'Areaproportionella Venn-diagram med två eller tre mängder (Python 3)'
            l = l.replace('areaviktade två- och\n trecirkel-venndiagram','areaproportionella Venn-diagram med två eller tre cirklar')
        elif n == 'python3-phpserialize':
            l = l.replace('dumps, laddningar och liknande funktioner','funktionerna dumps och loads')
        elif n == 'python3-pycallgraph':
            s = 'Python-bibliotek som skapar anropsgrafer för Python-program'
            l = l.replace('Den använder GraphViz för att generera samtalsdiagram','Biblioteket använder GraphViz för att generera anropsgrafer')
        elif n == 'python3-qt-material':
            l = l.replace('ett annat formatmall','en annan stilmall')
        elif n == 'python3-svgelements':
            s = 'Python-bibliotek för noggrann SVG-tolkning och geometrisk rendering'
            l = l.replace('parsningen','tolkningen').replace('SVG-parsning','SVG-tolkning').replace('parsas korrekt','tolkas korrekt')
            l = l.replace('ange robust parsade rotationsvinklar, objektfärger och använder\n naivt','ange tolkade rotationsvinklar och objektfärger samt använder\n direkt')
            l = l.replace('parsera vissa SVG\n robust','tolka SVG-data tillförlitligt')
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        elif n == 'python3-typeshed':
            l = l.replace('samt tredjepartspaket som bidragits av personer utanför\n dessa projekt','och för tredjepartspaket som har bidragits av personer utanför projekten')
        elif n == 'fonts-adf-tribun':
            l = wrap('Det här är typsnittet Tribun från Arkandis Digital Foundry. Det är en typsnittsfamilj som kan ersätta Times New Roman och har ett utseende som påminner om tidningstryck.')
        if n in {'python3-gguf', 'python3-matplotlib-venn', 'python3-pycallgraph', 'python3-typeshed'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        assert (s, l) != (r['candidate_short'], r['candidate_long']), n
        r.update(comparison='needs_correction', comparison_note=NOTES[n])
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=NOTES[n]))
    write('DDTP-ubuntu-comparisons-016.json', rows)
    write('DDTP-ubuntu-proposals-016.json', proposals)
    write('DDTP-ubuntu-equivalent-016.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
