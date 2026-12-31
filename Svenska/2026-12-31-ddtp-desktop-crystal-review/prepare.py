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
reviews = {'qml-module-org-ukui-sidebar-items': ('Insticksprogram för objekt i UKUI:s sidofält', ['Paketet tillhandahåller QML-modulen med olika komponenter för objekt i sidofältet i programmet UKUI Sidebar.']), 'qml6-module-biometryd': ('Qt 6 QML-bindningar för biometryd', ['biometryd förmedlar och multiplexar åtkomst till biometriska enheter i systemet så att program och systemkomponenter kan använda dem för att identifiera och verifiera användare.', 'Det här paketet innehåller Qt 6 QML-bindningarna för biometryd.']), 'qml6-module-lomiri-onlineaccounts': ('API för Online Accounts för Qt 6 QML-program', ['Modulen ger åtkomst till det nya Online Accounts-API:t från Qt 6 QML-program.']), 'qml6-module-lomiri-onlineaccounts-client': ('Panelbibliotek för Lomiri Online Accounts för Qt 6 QML-program', ['Denna Qt 6 QML-modul erbjuder ett API som låter program öppna systeminställningarna för Lomiris Online Accounts för att begära att konton skapas eller konfigureras.']), 'r-cran-crystract': ('Verktyg för bearbetning av data i kristallografiska informationsfiler (CIF)', ['Paketet innehåller funktioner för att tolka kristallografiska informationsfiler (CIF) och extrahera viktiga data, såsom kemiska formler, enhetscellens parametrar, atomkoordinater och symmetrioperationer. Det innehåller också verktyg för att beräkna avstånd mellan atomer, identifiera bundna atompar med olika algoritmer (minimum_distance, brunner_nn_reciprocal, econ_nn, crystal_nn), bestämma antalet närmaste grannar och beräkna bindningsvinklar. Paketet underlättar förberedelse av kristallografiska data för vidare analys, däribland tillämpningar av maskininlärning inom materialvetenskap.'])}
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
