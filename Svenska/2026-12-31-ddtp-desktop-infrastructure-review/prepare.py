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
reviews = {'r-cran-opencv': ('Bindningar till datorvisionsbiblioteket OpenCV', ['Paketet gör några av OpenCV:s tillgängliga algoritmer åtkomliga, till exempel för att läsa QR-koder och upptäcka kanter, kroppar eller ansikten. De kan användas för att analysera stillbilder eller filtrera direktsänd video från en kamera.']), 'rauc-hawkbit-updater': ('Uppdateringsdemon som förmedlar mellan RAUC och hawkBit', ['rauc-hawkbit-updater är en lättviktig demon för inbyggda Linuxsystem som integrerar uppdateringsramverket RAUC med Eclipses server hawkBit för enhetshantering och uppdateringar.', 'Demonen förmedlar mellan hawkBit och RAUC. Den hanterar begäranden om distribution av uppdateringar, startar installationer med RAUC och rapporterar distributionsstatus och resultat till hawkBit-servern.']), 'rbootd': ('Demon för fjärruppstart', ['rbootd-demonen används för att starta vissa HP-arbetsstationer över nätverket, till exempel i serierna 9000/300 och 9000/400. Den kan också starta vissa PA-RISC-arbetsstationer, till exempel 9000/730. Den hanterar det första steget i uppstartssekvensen och kan användas för att starta Linux, NetBSD eller HPUX (HP-UX).']), 'redis-module-knot': ('Redis-modul för Knot DNS', ['Paketet tillhandahåller en Redis-modul för kommunikation med Knot DNS.', 'Knot DNS utvecklas av CZ.NIC Labs, forsknings- och utvecklingsavdelningen hos registret för .CZ. Det lämpar sig väl för att driva allt från rotzonen och toppdomänen till många mindre, vanliga domännamn.']), 'resource-agents-paf': ('PostgreSQL-resursagent för Pacemaker', ['PostgreSQL Automatic Failover (PAF) är en ny OCF-resursagent för PostgreSQL. Målet är att hålla administrationen av Pacemaker tydligt åtskild från administrationen av PostgreSQL för att göra hanteringen enkel, väldokumenterad och ändå kraftfull.', 'Den stöder endast PostgreSQL-kluster med flera tillstånd (master och slave).']), 'robotraconteurgen': ('Kodgenerator för Robot Raconteur', ['Robot Raconteur är ett kommunikationsramverk för robotteknik och automation. Det här paketet tillhandahåller verktyget RobotRaconteurGen för att generera thunk-kod från robdef-filer.']), 'ruby-css-inline': ('Snabbt bibliotek för att infoga CSS i HTML-attributet style', ['`css_inline` infogar CSS direkt i HTML-dokument med komponenter från Mozillas Servo-projekt. Denna process är viktig när man skickar HTML-e-post eftersom man behöver använda attributet `style` i stället för taggarna `style`.'])}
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
