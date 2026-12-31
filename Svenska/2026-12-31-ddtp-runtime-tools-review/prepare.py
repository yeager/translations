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
reviews = {'stabber': ('Stubbad XMPP-server (Jabber)', ['Stabber fungerar som en stubbad XMPP-tjänst för testning och stöder:', ' * sändning av XMPP-strofer\n * svar på XMPP-strofer med fördefinierade svar, efter ID och frågans namnrymd\n * kontroll av att XMPP-strofer har tagits emot\n * C-API\n * HTTP-API']), 'stompserver': ('STOMP-meddelandeserver i Ruby', ['Stompserver är en meddelandeserver för STOMP med stöd för flera FIFO-baserade köbakänder, däribland fil, dbm, minne och Active Record. Den stöder grundläggande autentisering och köövervakning.']), 'stubble': ('UEFI-kärnstub med stöd för att läsa in enhetsträd', ['En liten EFI-uppstartsstub för Linux-kärnan som samlar enhetsträd, en CHID-databas och kärnan. Stubben hittar ett matchande enhetsträd utifrån CHID som genereras från SMBIOS och läser in det innan den kör den inbäddade kärnan.']), 'sunlight': ('Loggning och övervakning av certifikattransparens (program)', ['Sunlight är en produktionsklar loggimplementation för Static Certificate Transparency (https://c2sp.org/static-ct-api) som är utformad för skalbarhet, enkel drift och lägre kostnader.', 'Ytterligare resurser finns på https://sunlight.dev/ , däribland testloggar, en formell specifikation av övervaknings-API:t och ett utförligt designdokument som beskriver avvägningarna bakom utformningen.', 'Paketet innehåller kommandoradsverktyget sunlight.']), 'supercell': ('Generering av kristallstrukturer med substitutioner och partiell beläggning', ['supercell är en kombinatorisk metod för att generera strukturer och modellera atomsubstitutioner och partiell beläggning på lokal nivå i kristaller. Det använder supercellsapproximation och en uppräkningsalgoritm för att omvandla strukturer med vakanser eller substitutioner till strukturer med ”binär” beläggning. Programmet används främst för att förbereda DFT-beräkningar av exempelvis batterimaterial och halvledare.']), 'supercronic': ('Crontab-kompatibel jobbkörare, optimerad för behållare', ['Supercronic är en crontab-kompatibel jobbkörare som är särskilt utformad för att köras i behållare.', 'Supercronic loggar till stdout/stderr, stöder JSON-loggning, skickar signaler till hela processgruppen när ett jobb avslutas, exponerar en slutpunkt för Prometheus-mätvärden, läser om crontab-filer utan omstart via inotify och hanterar städning av zombieprocesser som PID 1.'])}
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
