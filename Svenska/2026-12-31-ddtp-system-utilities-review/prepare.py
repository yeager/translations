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
reviews = {'sysrepo-plugind': ('YANG-baserat datalager för konfiguration och driftstatus (demon)', ['Program kan använda sysrepo för att lagra konfiguration som modelleras enligt den tillhandahållna YANG-modellen i stället för att exempelvis använda platta konfigurationsfiler. Sysrepo säkerställer att data i datalagret är konsistenta och upprätthåller de datavillkor som YANG-modellen anger.', 'Sysrepo kan enkelt integreras med hanteringsagenter som NETCONF- eller RESTCONF-servrar med hjälp av samma klientbiblioteks-API som program använder för att komma åt sin konfiguration.', 'Det här paketet innehåller demonen för att gruppera sysrepo-insticksprogram.']), 'systemd-standalone-shutdown': ('Fristående avstängningsprogram för exitrd', ['Fristående avstängningsprogram med minimala beroenden. Paketet står i konflikt med huvudpaketet systemd och är avsett för minimala exitrd-avbildningar. Det är inte avsett för normala system.']), 'ta-lib-dev': ('Bibliotek för teknisk analys av finansmarknadsdata (utvecklingsfiler)', ['TA-Lib är en samling bibliotek med vanliga funktioner för teknisk analys av finansiella marknadsdata. Det innehåller över 130 tekniska indikatorer och kan känna igen ljusstakemönster.', 'Det här paketet innehåller C-headerfiler och utvecklingsbibliotek.']), 'task-georgian': ('Georgisk språkmiljö', ['Den här uppgiften installerar paket och dokumentation på georgiska för att hjälpa georgisktalande personer att använda Debian.']), 'tfdocgen': ('Dokumentationsgenerator för TiLP-ramverket', ['Programmet tfdocgen används av biblioteken libti*2 för att generera HTML-dokumentation från källkod och övriga filer. Paketet behövs bara om du vill utveckla biblioteken libti*2.']), 'tirex-example-map': ('Exempel på kartdata och konfiguration för Tirex', ['Paketet innehåller allt som behövs för att koppla ihop Tirex med Mapnik och webbservern Apache2. Efter installationen kan kartan visas i en webbläsare på http://localhost/tirex-example-map']), 'tiup': ('Komponenthanterare för TiDB', ['TiUP är ett verktyg för att hantera TiDB-komponenter som gör det enkelt att installera, uppdatera och underhålla olika delar av TiDB-ekosystemet. Det förenklar konfiguration och hantering av TiDB-kluster för både utvecklare och administratörer. Med TiUP kan du snabbt distribuera och skala TiDB-kluster för att uppnå hög tillgänglighet och prestanda.']), 'tone-generator-scripts': ('Tongenerator för telefoni (testskript)', ['Tone Generator är en enkel demon som genererar toner för uppspelning, däribland DTMF-toner från telefonens knappsats, toner som visar samtalets status och andra telefonirelaterade toner.', 'Telefoniutrustningen i Lomiri behöver Tone Generator.', 'Paketet innehåller några testskript.']), 'ucimf-openvanilla': ('Samling av OpenVanilla-inmatningsmetoder för ucimf', ['Paketet innehåller en samling OpenVanilla-inmatningsmetoder för ucimf som användare kan använda som rekommenderade fungerande inmatningsmetoder.'])}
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
