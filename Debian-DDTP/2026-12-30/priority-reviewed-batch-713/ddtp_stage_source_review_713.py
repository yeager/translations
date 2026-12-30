#!/usr/bin/env python3
"""Stage two source-compared fixes for rejected local drafts."""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'm4': (
  'Språk för makrobearbetning',
  ' GNU m4 är en implementation av den traditionella UNIX-\n makroprocessorn. Den är till största delen kompatibel med SVR4 men har\n några utökningar, till exempel hantering av fler än 9 positionsparametrar\n till makron. m4 har också inbyggda funktioner för att inkludera filer,\n köra skalkommandon och utföra aritmetik. Autoconf behöver GNU m4 för\n att generera configure-skript, men inte för att köra dem.',
  'Compared SVR4 compatibility, positional parameters and the Autoconf distinction.'),
 'aptitude': (
  'Terminalbaserad pakethanterare',
  ' aptitude är en pakethanterare med flera användbara funktioner, bland annat\n en mutt-liknande syntax för flexibel paketmatchning, bevarande av\n användaråtgärder i stil med dselect, möjlighet att hämta och visa\n Debians ändringsloggar för de flesta paket samt ett kommandoradsläge\n som liknar apt-gets.\n .\n aptitude är dessutom Y2K-kompatibelt, inte fettbildande, naturligt\n renande och rumsrent.',
  'Preserved package matching, action persistence, changelogs and the humorous final paragraph.'),
 'python3-lazr.uri': (
  'Bibliotek för parsning, manipulering och generering av URI:er',
  ' Ett fristående Python-bibliotek som är enkelt att återanvända för\n parsning, manipulering och generering av URI:er. Med det kan du extrahera\n delar av en URL, jämföra URI:er för att se om den ena innehåller den andra,\n söka efter URI:er i text och mycket annat.\n .\n Detta paket innehåller biblioteket för Python 3.x.',
  'Compared URI parsing, containment checks, text search and the Python version.'),
 'libxml-twig-perl': (
  'Perlmodul för bearbetning av stora XML-dokument i trädform',
  ' Modulen XML::Twig ger ett sätt att bearbeta XML-dokument. Den bygger på\n XML::Parser.\n .\n Modulen erbjuder ett trädgränssnitt till dokumentet och gör det samtidigt\n möjligt att skriva ut de delar som har bearbetats helt.\n .\n Den minimerar resursanvändningen (CPU och minne) genom att bara bygga\n trädet för de delar av dokumenten som behöver bearbetas, med hjälp av\n alternativen twig_roots och twig_print_outside_roots. Metoderna finish och\n finish_print bidrar också till högre prestanda.\n .\n XML::Twig försöker göra enkla saker lätta och tar därför hand om många\n av de vanligtvis besvärliga, men ibland nödvändiga, funktionerna i XML och\n XML::Parser.',
  'Compared tree construction, streaming output, resource usage and exact option names.'),
 'irqbalance': (
  'Demon för fördelning av avbrott på SMP-system',
  ' Demon som fördelar avbrott mellan flera CPU:er, vilket kan ge bättre\n prestanda och jämnare I/O-belastning på SMP-system. Paketet är särskilt\n användbart på system med flerkärniga processorer, eftersom avbrott\n vanligtvis bara hanteras av den första kärnan.\n .\n Observera att irqbalance inte är användbart om du har färre än två\n processorkärnor.',
  'Compared interrupt distribution, I/O balance and the minimum core condition.'),
 'libxnvctrl0': (
  'NV-CONTROL-tillägg för X (körningsbibliotek)',
  ' NV-CONTROL-tillägget ger X-klienter möjlighet att fråga efter och ställa in\n konfigurationsparametrar för X-drivrutinen från NVIDIA. Det tillstånd som\n tillägget anger antas bestå endast under den aktuella servergenerationen.\n .\n Detta paket innehåller det delade biblioteket.',
  'Compared X client configuration, the server-generation lifetime and the shared library.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-713.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status']!='needs_check'
            or sha(source['original_short'],source['original_long'])!=prior['source_sha256']
            or candidate_sha(source)!=prior['candidate_sha256']):
            raise ValueError(name+': source or prior status changed')
        row = dict(source,candidate_short=short,candidate_long=long,
            review_stage='yeager_local',review_note=note,language_checked=True,
            second_pass_checked=False,advisory_only=True)
        validate(row)
        if structure_issues(row['original_long'],long) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-713-') as tmp:
        stage = Path(tmp)/batch.name
        write_json(stage,rows)
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
        qa = json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
        if (qa['batch_sha256']!=hashlib.sha256(stage.read_bytes()).hexdigest()
            or qa['all_five_reports_current']!=len(rows) or qa['lint_errors']):
            raise ValueError('Five-tool QA failed')
        with (ROOT/'.ddtp-independent-evidence.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            evidence = ROOT/'DDTP-separate-language-reviews.json'
            reviews = json.loads(evidence.read_text())
            for row in rows:
                reviews = [r for r in reviews if r['package']!=row['package']]
                reviews.append(dict(package=row['package'],source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),batch=batch.name,
                    review_method='local_assistant_source_comparison',review_note=row['review_note']))
            write_json(evidence,reviews)
            for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
                fd,temp = tempfile.mkstemp(dir=ROOT,prefix='.'+path.name+'.')
                os.close(fd)
                shutil.copyfile(path,temp)
                os.replace(temp,ROOT/path.name)
    print('Staged',len(rows),'source-compared corrections')

if __name__ == '__main__':
    main()
