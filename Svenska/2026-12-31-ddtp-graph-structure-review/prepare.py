import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
source = json.loads((root.parent / 'DDTP-review-workbench-local-072.json').read_text())
reviews = {'theseus-examples': ('Överlagra makromolekyler med metoden för största sannolikhet (exempel)', ['Theseus är ett program som samtidigt överlagrar flera makromolekylära strukturer. Det finner den optimala lösningen på överlagringsproblemet med metoden för största sannolikhet. Genom att ge varierande regioner lägre vikt och korrigera för korrelationer mellan atomer ger metoden mycket exakta strukturella inpassningar.', 'När makromolekyler med olika restsekvenser överlagras kasserar andra program och algoritmer rester som motsvarar luckor. Theseus använder däremot en ny överlagringsalgoritm som inkluderar alla data.', 'Paketet innehåller användningsexempel för Theseus.']), 'vg-docs': ('Dokumentation för verktyg som arbetar med genomiska variationsgrafer', ['Datastrukturer för variationsgrafer, utbytesformat, inpassning, genotypning och metoder för variantidentifiering', 'Variationsgrafer ger en kompakt kodning av sekvenserna i många genom. En variationsgraf, särskilt så som den implementeras i vg, består av:', ' * noder som är märkta med sekvenser och ID:n\n * kanter som förbinder två noder via någon av deras respektive ändar\n * vägar som beskriver genom, sekvensinpassningar och annoteringar, till exempel genmodeller och transkript, som vägar genom noder förbundna med kanter', 'Modellen liknar flera sekvensgrafer som har använts vid sammanfogning och multipel sekvensinpassning. Vägar ger koordinatsystem i förhållande till de genom som kodats i grafen, så att stabila mappningar kan skapas även om grafens struktur ändras.', 'Det här paketet tillhandahåller dokumentationen.'])}
rows = []
def wrap_paragraph(p):
    lines = []
    for line in p.splitlines():
        if line.startswith(' * '):
            lines.append(textwrap.fill(line[3:], 79, initial_indent='  * ', subsequent_indent='    ',
                                       break_long_words=False, break_on_hyphens=False))
        else:
            lines.append(textwrap.fill(line, 79, initial_indent=' ', subsequent_indent=' ',
                                       break_long_words=False, break_on_hyphens=False))
    return '\n'.join(lines)
for name, (short, paragraphs) in reviews.items():
    meta = next(r for r in source if r['package'] == name)
    assert sha(meta['original_short'], meta['original_long']) == meta['source_sha256']
    row = {k: meta[k] for k in ('package', 'description_id', 'description_md5', 'popcon_rank',
                                'original_short', 'original_long', 'source_sha256')}
    row.update(candidate_short=short, candidate_long=(chr(10)+" ."+chr(10)).join(map(wrap_paragraph, paragraphs)),
               language_checked=True, live_source_checked=True, second_pass_checked=False,
               approved=False, submitted=False)
    validate(row)
    print(name, 'structure', structure_issues(row['original_long'], row['candidate_long']),
          'triage', triage(row)['issues'], 'surface', issues(row))
    rows.append(row)
(root / 'draft.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + chr(10))
