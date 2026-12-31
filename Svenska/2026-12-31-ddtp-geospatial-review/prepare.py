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
reviews = {'python3-vultr': ('API-klient för Vultr.com', ['Ett klientbibliotek för Vultr.com API.']), 'python3-xarray-safe-s1': ('Python-läsare för Sentinel-1-filer i SAFE-format med xarray', ['`safe_s1` använder `xarray.open_rasterio` och `rasterio` för att läsa `digital_number` från en SAFE-produkt och returnera ett xarray-dataträd.', 'Tabellerna med uppslagsvärden (LUT) avkodas från XML-filer enligt ESA:s produktspecifikation för Sentinel-1.', '`safe_s1.metadata.Sentinel1reader` är huvudklassen och innehåller ett xarray-dataträd med användbara data.']), 'python3-xradarsat2': ('Läsare för RadarSat2 L1 SAR-filer', ['En effektiv läsare för RadarSat2 SAR-data på nivå 1 för Python-program, baserad på xarray och Dask.']), 'python3.15-nopie': ('Pythontolk länkad utan PIE (version 3.15)', ['Paketet innehåller en tolk som inte har byggts som en positionsoberoende körbar fil. Tolken ersätter sökvägen till körfilen python3.15 och gör den tolk som byggts med PIE tillgänglig som python3.15-pie.']), 'python3-xcube-resampling': ('Rumsliga omsamplingsalgoritmer på låg nivå med stöd för Dask', ['xcube-resampling tillhandahåller effektiva algoritmer för att omvandla datauppsättningar till olika rumsliga rutnätsmappningar. Det är utformat för geospatiala arbetsflöden som behöver flexibel omsampling och omprojektion.', 'Funktioner:\n * Affin omsampling – enkel omsampling med hjälp av affina transformationer\n * Omprojektion – omvandla datauppsättningar mellan olika koordinatreferenssystem (CRS)\n * Rektifiering – omvandla oregelbundna rutnät till regelbundna, välstrukturerade rutnät', 'Alla metoder fungerar med uppdelade xarray.Dataset-objekt som läses in vid behov. Dask ger stöd för skalbar beräkning utanför arbetsminnet.'])}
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
