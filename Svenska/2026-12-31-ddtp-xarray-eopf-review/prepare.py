import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
meta = next(r for r in json.loads((root.parent / 'DDTP-review-workbench-local-072.json').read_text())
            if r['package'] == 'python3-xarray-eopf')
assert sha(meta['original_short'], meta['original_long']) == meta['source_sha256']
paragraphs = [
    "En implementation av en xarray-backend för ESA:s EOPF-dataprodukter i Zarr-format.",
    'När paketet har installerats kan användaren ange en ny xarray-backend med namnet `"eopf-zarr"` för att öppna EOPF-exempelprodukter. Den har två driftlägen, standardläget för analys och det inbyggda läget. Båda lägena gör det möjligt att',
    """ * öppna EOPF-exempelprodukter från det lokala filsystemet eller från deras ursprungliga objektlagring med webbadresser som använder protokollen `https` eller `s3`;
 * öppna hela produkter som `xarray.DataTree` eller `xarray.Dataset`;
 * öppna en undergrupp som `xarray.Dataset`. Detta fungerar med lokala filsystem eller `s3`-adresser.""",
    "Standardläget för analys syftar till att presentera EOPF-dataprodukterna på ett praktiskt sätt som gör dem redo för analys. Det har följande funktioner:",
    """ * Öppna de djupt nästlade EOPF-produkterna som platta `xarray.Dataset`-objekt.
 * Sampla om alla band och kvalitetsbilder till en enda upplösning som användaren anger, så att de rumsliga dimensionerna enbart blir `x` och `y`.
 * Ange omsamplingen genom att välja interpoleringsmetoder för uppskalning och aggregeringsmetoder för nedskalning.
 * Referera datauppsättningarna rumsligt enligt CF med en gemensam variabel för rutnätsmappning, `spatial_ref`.
 * Lägg till andra CF-kompatibla metadata, såsom flaggvärden och deras betydelser för pixelkvalitet, till exempel scenklassificeringen för Sentinel-2 (variabeln `scl`).""",
    "Det inbyggda läget ändrar inget innehåll eller några data utan delegerar i huvudsak arbetet till den inbyggda `zarr`-backendens gränssnitt."
]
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
row = {k: meta[k] for k in ('package', 'description_id', 'description_md5', 'popcon_rank',
                            'original_short', 'original_long', 'source_sha256')}
row.update(candidate_short="EOPF Zarr-backend för xarray",
           candidate_long='\n .\n'.join(map(wrap_paragraph, paragraphs)),
           language_checked=True, live_source_checked=True, second_pass_checked=False,
           approved=False, submitted=False)
validate(row)
print('structure', structure_issues(row['original_long'], row['candidate_long']))
print('triage', triage(row)['issues'])
print('surface', issues(row))
(root / 'draft.json').write_text(json.dumps([row], ensure_ascii=False, indent=2) + '\n')
