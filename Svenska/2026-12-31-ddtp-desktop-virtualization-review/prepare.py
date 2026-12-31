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
reviews = {'ukui-service-manager': ('Verktyg för hantering av UKUI-sessioner och systemtjänster', ['Paketet tillhandahåller körfiler och hjälpverktyg för UKUI:s tjänstehanterare.', 'Det innehåller komponenter för att registrera, starta och hantera tjänster för användarsessioner och systemet via integration med systemd och D-Bus.']), 'ukui-sni-watcher': ('Implementering av Status Notifier Watcher', ['Paketet tillhandahåller en bakgrundstjänst baserad på protokollet Status Notifier Watcher för skrivbordsmiljön UKUI. Tjänsten är backend för ukui-widget-system-tray.']), 'vinyl-cache-doc': ('Dokumentation för Vinyl Cache', ['Paketet innehåller HTML-dokumentation för Vinyl Cache.']), 'vmms-worker': ('OpenStack-schemaläggare för VM-migrering (arbetardemon)', ['VM Migration Scheduler (vmms) är ett OpenStack-projekt som gör det möjligt att schemalägga migrering av virtuella maskiner från ett moln till ett annat. Dess API låter användare lägga till, lista och ta bort virtuella maskiner i Mistrals arbetsflödesschemaläggare. Arbetaren kan schemalägga migreringar av virtuella maskiner under ett tidsfönster.', 'Paketet tillhandahåller arbetardemonen.']), 'webext-folder-account': ('Hantera konton per mapp', ['Tillägget låter dig koppla användarkonton och identiteter till specifika mappar. Det är användbart när flera användare delar TB eller när du hanterar e-postlistor.']), 'xen-hypervisor-4.20-arm64': ('Xen-hypervisor för ARM64', ['Hypervisorn är kärnan i Xen. Den startas av starthanteraren och styr processorn och minnet, som den delar mellan den administrativa domänen (Domain 0) och de virtuella gästsystemen.']), 'xen-hypervisor-4.20-arm64-dbg': ('Felsökningssymboler för Xen-hypervisorn på ARM64', ['Paketet tillhandahåller separata felsökningssymboler för Xen-hypervisorn.'])}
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
