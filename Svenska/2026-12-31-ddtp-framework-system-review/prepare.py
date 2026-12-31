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
reviews = {'python3-xiaomi-ble': ('Tolk för Xiaomi BLE-enheter', ['Hantera Xiaomi BLE-enheter.']), 'qcom-firmware-extract': ('Skript för att extrahera Qualcomm-fast programvara från en Windows-partition', ['Paketet innehåller ett skript för att extrahera fast programvara från datorer med Qualcomm Snapdragon X Elite, till exempel ThinkPad T14s Gen 6. Det är en tillfällig lösning tills den fasta programvaran kan distribueras vidare under en lämplig licens.']), 'refstack-client': ('Klient för validering av OpenStack-plattformar', ['Refstack-client är ett kommandoradsverktyg som låter dig köra Tempest-tester enligt konfigurationer som du anger. När Tempest har körts kan verktyget skicka data från godkända tester till en RefStack API-server.']), 'ruby-eb': ('Gränssnitt till EB-biblioteket för Ruby', ['Ett tillägg till EB-biblioteket <URL:http://www.sra.co.jp/people/m-kasahr/eb/> för åtkomst till böcker på CD-ROM i bland annat EPWING- och EB-format.']), 'sackd': ('Slurm-demon för autentisering och autentiseringsuppgifter', ['Slurm Workload Manager är ett system med öppen källkod för resurshantering i kluster och schemaläggning av jobb. Det eftersträvar enkelhet, skalbarhet, portabilitet, feltolerans och oberoende av sammankopplingsteknik. Paketet innehåller Slurms kioskdemon för autentisering och autentiseringsuppgifter.']), 'sail-ocaml': ('Språket Sail beskriver processorers instruktionssemantik', ['Sail är ett språk för att beskriva semantiken för processorers instruktionsuppsättningsarkitektur (ISA). Målet är ett språk som är lätt att använda för ingenjörer och liknar leverantörernas pseudokod när det beskriver instruktionernas semantik. Det är i huvudsak ett imperativt språk av första ordningen med lättviktig beroendetypning för numeriska typer och bitvektorlängder, som kontrolleras automatiskt med Z3. Det har använts i flera artiklar som finns på http://www.cl.cam.ac.uk/~pes20/sail/', 'Verktyg och stödfiler för OCaml för språket Sail.']), 'seastar-dev': ('Högpresterande C++-ramverk för serverprogram', ['Seastar är ett händelsestyrt ramverk med hög prestanda för att bygga skalbara serverprogram. Det har en arkitektur utan delade resurser och stöder asynkron programmering med futures.', 'Paketet innehåller utvecklingsfilerna och headerfilerna som behövs för att bygga program med Seastar.']), 'xen-system-arm64': ('Xen-system på ARM64 (metapaket)', ['Paketet är beroende av den senaste Xen-hypervisorn för ARM64 och Xen-verktygen.']), 'xrootd-s3-http': ('Filsystemsinsticksprogram för S3/HTTP/Globus för XRootD', ['Dessa filsystemsinsticksprogram för XRootD gör det möjligt att tillhandahålla objekt från S3- och HTTP-bakänder via en XRootD-server.']), 'yasi-daemon': ('Yasi-demon på serversidan', ['Yasi är ett nytt experimentellt installationsprogram för system.', 'Denna backend för Yasi är skriven i Python med Flask.', 'Arbetet befinner sig i ett mycket tidigt skede. Använd med försiktighet.', 'Gränssnittet konfigurerar värden i en YAML-fil som sedan bearbetas som ett recept med dmm-verktygen.', 'Obs! Vanligtvis konfigureras detta av experter som har läst dokumentationen och lagt till en konfiguration för ett installationsprogram. Det är inte avsett att installeras av slutanvändare.', 'Dessutom är detta fortfarande mycket experimentellt och många funktioner fungerar inte eller kan vara farliga att använda.']), 'yasi-webclient': ('Webbgränssnitt för systeminstaller', ['Startar webbgränssnittet för system-installer i en lokal webbläsare.'])}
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
