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
reviews = {'qcat-examples': ('Demultiplexering av Oxford Nanopore-avläsningar från FASTQ-filer (exempel)', ['Qcat är ett kommandoradsverktyg för att demultiplexera Oxford Nanopore-avläsningar från FASTQ-filer. Det tar emot FASTQ-filer med basbestämda avläsningar och delar upp dem i separata FASTQ-filer utifrån deras streckkoder. Qcat gör demultiplexeringsalgoritmerna i albacore/guppy och EPI2ME tillgängliga för lokal användning med FASTQ-filer. För närvarande implementerar qcat EPI2ME-algoritmen.', 'Paketet innehåller exempel för att testa qcat.']), 'shovill-examples': ('Testdata för shovill', ['Shovill är en arbetskedja som använder SPAdes som kärna men ändrar stegen före och efter den huvudsakliga sammanfogningen för att ge liknande resultat på kortare tid. Shovill stöder också andra sammanfogningsverktyg som SKESA, Velvet och Megahit, så att för- och efterbearbetningen i Shovill kan användas även med dem.', 'Paketet innehåller testdata som kan användas för att testa paketet.']), 'srf-doc': ('Specifikationsdokument för DNA-sekvensdata i SRF-format', ['SRF (Sequence Read Format) är ett generellt format som kan lagra data från vilken DNA-sekvenseringsteknik som helst. Det är därför tillräckligt flexibelt för att lagra data från nuvarande och framtida sekvenseringstekniker med låg kostnad för implementering. Fördelarna omfattar ett enda indatafilformat för alla efterföljande program och ett index för uppslagning av avläsningar, så att efterföljande format kan referera till avläsningar utan att duplicera all avläsningsspecifik information.', 'Paketet innehåller version 1.3.2 av specifikationen.']), 'ssake-examples': ('Exempeldata för SSAKE, en genomassemblerare för korta avläsningar', ['Paketet innehåller testsekvenser för SSAKE, ett genomikprogram för att sammanfoga miljontals mycket korta DNA-sekvenser.', 'Anvisningar för hur testdata används finns i /usr/share/doc/ssake/SSAKE.readme.gz när paketet `ssake’ har installerats.'])}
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
