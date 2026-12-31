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
reviews = {'ruby-dry-struct': ('Typade strukturer och värdeobjekt', ['dry-struct är ett Ruby-paket som bygger på dry-types och tillhandahåller ett Virtus-liknande DSL för att definiera typade strukturklasser.']), 'ruby-gapic-common': ('Gemensam kod för GAPIC-genererade API-klienter', ['gapic-common är en uppsättning moduler med gemensam kod som underlättar utvecklingen av API:er för klienter och servrar baserade på gRPC och Googles API-konventioner. Programkod behöver sällan använda de flesta klasserna i biblioteket direkt. Kod som genereras automatiskt från API-definitionsfiler i Googles API:er kan däremot använda tjänster som strömning av sidor för att ge anropare ett smidigare och mer idiomatiskt API.']), 'ruby-goldiloader': ('Automatisk förhandsinläsning av Rails-associationer', ['Läser automatiskt in Rails-associationer i förväg när de traverseras.']), 'shoutidjc': ('Bibliotek för ljudsändning med IDJC-tillägg (källklient)', ['Ett bibliotek för att kommunicera med och skicka data till ljudströmningsservrar för Icecast och Icecast 2. Det hanterar socketanslutningen och tidpunkten för dataöverföringen samt hindrar felaktiga data från att nå servern.', 'Paketet tillhandahåller källklienten för Icecast.']), 'ukui-menu-ernie-bot': ('AI-assistanstillägg för UKUI-menyn', ['Paketet tillhandahåller ett AI-assistanstillägg för UKUI:s skrivbordsmeny. Det integrerar ERNIE Bots konversationsfunktioner i menyn, inklusive sessionshantering, meddelandehantering och lokaliserade användargränssnittsfiler.']), 'ukui-menu-recent-file': ('Tillägg för senast använda filer i UKUI-menyn', ['Paketet tillhandahåller ett tillägg för senast använda filer i UKUI:s skrivbordsmeny. Det visar nyligen öppnade filer, gör det möjligt att öppna dem snabbt från menyn och erbjuder snabbmenyåtgärder som att öppna filernas platser och rensa poster.']), 'ukui-notification-server': ('Implementering av freedesktops specifikation för aviseringar', ['Paketet tillhandahåller en implementering av freedesktops aviseringsspecifikation för skrivbordsmiljön UKUI. Det är backendtjänsten för ukui-sidebar.']), 'ukui-search': ('Skrivbordsprogram för användarövergripande sökning', ['Paketet innehåller ett användargränssnitt med globala sökfunktioner för bland annat program, inställningar och filer.']), 'zaqar-server': ('OpenStack-meddelandeköer som tjänst – API-server', ['Zaqar är en molnbaserad meddelandetjänst för webbutvecklare som stöder flera klientorganisationer. Den kombinerar idéerna från Amazons SQS med ytterligare semantik för att kunna sända händelser till flera mottagare.', 'Tjänsten har ett fullständigt RESTful-API som utvecklare kan använda för att skicka meddelanden mellan olika komponenter i sina SaaS- och mobilprogram med hjälp av flera kommunikationsmönster. Under API:t finns en effektiv meddelandemotor som utformats med skalbarhet och säkerhet i åtanke.', 'Andra OpenStack-komponenter kan integreras med Zaqar för att visa händelser för slutanvändare och kommunicera med gästagenter som körs i lagret ”over-cloud”. Molnoperatörer kan använda Zaqar för att erbjuda sina kunder motsvarigheter till SQS och SNS.', 'Paketet innehåller API-servern som klienterna ansluter till.']), 'zaqar-tempest-plugin': ('OpenStack Integration Test Suite – Zaqar-insticksprogram', ['Tempest är en uppsättning integrationstester som körs mot ett aktivt OpenStack-kluster för att kontrollera att alla komponenter fungerar som förväntat. Tempest startar och stoppar virtuella maskiner för att kontrollera att molnet fungerar som förväntat.', 'Paketet innehåller insticksprogrammet för Zaqar.'])}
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
