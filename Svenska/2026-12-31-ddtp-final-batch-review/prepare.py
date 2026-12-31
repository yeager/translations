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
reviews = {'python3-unifi-discovery': ('Identifiera UniFi-enheter', ['Modulen unifi-discovery identifierar Ubiquiti UniFi-enheter i ett lokalt nätverk. Den är särskilt användbar för nätverksadministratörer och automatiseringsskript som behöver identifiera UniFi-maskinvara, till exempel åtkomstpunkter, switchar och gateways, utan manuell konfiguration. Modulen stöder asynkrona operationer och är utformad för att integreras med Python 3-program.']), 'ragout-examples': ('Reference-Assisted Genome Ordering UTility (exempeldata)', ['Ragout (Reference-Assisted Genome Ordering UTility) är ett verktyg för att ordna sekvensfragment på kromosomnivå med hjälp av flera referenser. Utifrån inledande fragment (kontiger eller ställningar) och en eller flera besläktade referenser (fullständiga eller preliminära) skapar det en sammanfogning på kromosomnivå i form av en uppsättning ställningar.', 'Metoden bygger på analys av genomomlagringar, som inversioner eller kromosomala translokationer, mellan indatagenomen och på att rekonstruera målgenomets mest parsimoniska struktur.', 'Ragout stöder både små och stora genom, även av däggdjurs storlek och komplexitet. Möjligheterna att sammanfoga mycket polymorfa genom är för närvarande begränsade.', 'Paketet innehåller exempeldata för att testa Ragout.']), 'sibelia-examples': ('Verktyg för jämförande genomik (exempeldata)', ['Sibelia (Synteny Block ExpLoration tool) är ett verktyg för jämförande genomik. Det hjälper biologer att analysera genomiska variationer som korrelerar med patogener eller genomiska förändringar som hjälper mikroorganismer att anpassa sig till olika miljöer. Sibelia kan också användas för att studera evolution och genomomlagringar hos flera stammar av mikroorganismer.', 'Sibelia kan användas för att hitta:', ' 1) delade regioner,\n 2) regioner som finns i en grupp genom men inte i andra,\n 3) omlagringar som omvandlar ett genom till andra genom.', 'Paketet innehåller exempeldata för Sibelia.']), 'sideretro': ('Arbetskedja för att upptäcka somatiska insättningar av nya retrokopior', ['sideRETRO är ett bioinformatiskt verktyg som är utformat för att upptäcka somatiska insättningar av retrokopior, även kallade retroCNV:er, i data från helgenomsekvensering (WGS) och helexomsekvensering (WES).', 'Retrokopior, även kallade processade pseudogener, är sekvenser som härrör från proteinkodande gener. De uppstår när dessa gener dupliceras genom att deras mogna budbärar-RNA transponeras med hjälp av LINE-1:s enzymmaskineri. Retrokopior kan vara fixerade, vilket innebär att de finns i alla genom hos en viss art, inklusive artens referensgenom, eller ofixerade (polymorfa, i könsceller eller somatiska), då de kallas retroCNV:er. Medan fixerade retrokopior har fått stor uppmärksamhet inom forskningen är kunskapen om retroCNV:er fortfarande begränsad, till stor del på grund av bristen på specialiserade bioinformatiska verktyg för att identifiera och annotera dem i DNA-sekvensdata.', 'sideRETRO är en särskild beräkningsalgoritm som upptäcker retrokopior som saknas i referensgenomet men finns i WGS- och WES-data från andra individer. Utöver att identifiera retroCNV:er annoterar sideRETRO flera egenskaper hos dessa händelser. Det ger information om insättningens genomiska koordinater, inklusive kromosom, insättningspunkt och DNA-sträng. Det bestämmer också händelsens genomiska sammanhang (exoniskt, introniskt eller intergeniskt), utför genotypning (förekomst eller frånvaro) och ger haplotypinformation (homozygot eller heterozygot).']), 'vt-examples': ('Verktyg för att identifiera korta varianter i genetiska sekvensdata (exempel)', ['vt är en verktygssamling som identifierar korta varianter i data från nästa generations sekvensering.', 'Vt-normalize är ett verktyg för att normalisera representationen av genetiska varianter i VCF. Variantnormalisering definieras formellt som en konsekvent, entydig och koncis representation av genetiska varianter. I vt finns en enkel generell algoritm som säkerställer detta.', 'Paketet innehåller några exempeldata.']), 'wtdbg2-examples': ('Exempel för wtdbg – de novo-sammanfogning av sekvenser', ['Wtdbg2 är ett verktyg för de novo-sammanfogning av långa, brusiga avläsningar från PacBio eller Oxford Nanopore Technologies (ONT). Det sammanfogar råa avläsningar utan felkorrigering och bygger sedan en konsensussekvens från mellanresultaten. Wtdbg2 kan sammanfoga det mänskliga genomet och även axolotlens genom på 32 Gb tiotals gånger snabbare än CANU och FALCON och samtidigt producera kontiger med jämförbar basnoggrannhet.', 'Paketet innehåller en testdatamängd samt exempelskript som kör några av Debians testsviter, även som autopkgtest.'])}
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
