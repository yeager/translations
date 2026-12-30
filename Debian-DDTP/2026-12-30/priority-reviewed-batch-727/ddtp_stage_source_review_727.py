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
import textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'binwalk': (
  'Verktygsbibliotek för analys av binärdata och körbar kod',
  ' Binwalk är ett verktyg som söker efter inbäddade filer och körbar kod i\n en given binäravbild. Det är särskilt utformat för att identifiera filer\n och kod som är inbäddade i avbilder av fast programvara. Binwalk använder\n biblioteket libmagic och är därför kompatibelt med magiska signaturer som\n skapats för Unix-verktyget file.\n .\n Binwalk innehåller också en egen fil med förbättrade magiska signaturer\n för filer som ofta förekommer i avbilder av fast programvara, såsom\n komprimerade filer och arkiv, firmwarehuvuden, Linuxkärnor, starthanterare\n och filsystem.\n .\n Detta paket är tomt eftersom det körbara verktyget redan tillhandahålls\n av biblioteket som paketet är beroende av.',
  'Compared firmware image analysis, libmagic compatibility and the empty metapackage.'),
 'r-cran-gitcreds': (
  'Hämta Git-autentiseringsuppgifter från GNU R',
  ' Hämta, ange och radera autentiseringsuppgifter i Gits lager för sådana\n uppgifter. Hantera GitHub-token och andra Git-autentiseringsuppgifter.\n Andra paket som behöver autentisera sig mot GitHub eller andra\n Git-arkiv kan använda detta paket.',
  'Compared credential-store operations and package integration.'),
 'libio-tee-perl': (
  'Modul för att fördela utmatning till flera filhandtag',
  ' IO::Tee-objekt kan användas för att multiplexera in- och utmatning på två\n olika sätt. Det första är att fördela utmatning till noll eller flera\n utmatningshandtag. IO::Tee-konstruktorn tar en lista med utmatningshandtag\n och returnerar ett kopplat filhandtag som kan skrivas till. När man skriver\n till det (med print eller printf) fördelar IO::Tee-objektet utmatningen till\n listan med handtag som ursprungligen skickades till konstruktorn. Som en\n genväg kan man också skicka en sträng eller en arrayreferens direkt till\n konstruktorn, varpå IO::File::new anropas med det eller de angivna argumenten.\n .\n Det andra sättet är att multiplexera inmatning från ett inmatningshandtag\n till noll eller flera utmatningshandtag medan den läses. IO::Tee-konstruktorn\n tar då ett inmatningshandtag följt av en lista med utmatningshandtag och\n returnerar ett kopplat filhandtag som kan både läsas från och skrivas till.\n Vid skrivning fördelar IO::Tee-objektet utmatningen till alla handtag som\n skickats till konstruktorn, enligt föregående stycke. Vid läsning läser\n objektet från inmatningshandtaget som gavs som första argument till\n IO::Tee-konstruktorn och skriver sedan alla lästa data till\n utmatningshandtagen som gavs som återstående argument.',
  'Compared both IO::Tee modes, constructor arguments and exact Perl names.'),
 'postgresql-client': (
  'Klientprogram för PostgreSQL (version med stöd)',
  ' Detta metapaket beror alltid på klientpaketet för den version av\n PostgreSQL som för närvarande stöds.\n .\n PostgreSQL är ett komplett objektrelationellt databashanteringssystem.\n Det stöder en stor del av SQL-standarden och är utformat för att användare\n ska kunna utöka det på många sätt. Bland funktionerna finns\n ACID-transaktioner, främmande nycklar, vyer, sekvenser, underfrågor,\n utlösare, användardefinierade typer och funktioner, yttre kopplingar samt\n samtidighetskontroll med flera versioner. Grafiska gränssnitt och bindningar\n för många programspråk finns också.',
  'Compared metapackage dependency and PostgreSQL features.'),
 'pulsemixer': (
  'Volymmixer för PulseAudio med curses-baserat kommandoradsgränssnitt',
  ' pulsemixer är en volymmixer på kommandoraden för PulseAudio som erbjuder\n ett anpassningsbart interaktivt användargränssnitt baserat på curses.',
  'Compared PulseAudio volume mixing and curses interface.'),
 'r-cran-formattable': (
  'Skapa formaterbara datastrukturer i GNU R',
  ' Tillhandahåller funktioner för att skapa formaterbara vektorer och\n dataramar. Formaterbara vektorer skrivs ut med textformatering, och\n dataramar kan använda flera typer av HTML-formatering för att förbättra\n läsbarheten hos data i tabellform på webbsidor.',
  'Compared vector text formatting and HTML data-frame formatting.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-727.json'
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
        row['candidate_long'] = '\n'.join(
            '\n'.join(textwrap.wrap(line.strip(), width=78, initial_indent=' ',
                subsequent_indent=' ', break_long_words=False, break_on_hyphens=False))
            if len(line)>80 else line for line in row['candidate_long'].splitlines())
        validate(row)
        if structure_issues(row['original_long'],row['candidate_long']) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-727-') as tmp:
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
            existing = {r['package'] for r in reviews}
            collisions = existing.intersection(r['package'] for r in rows)
            if collisions:
                raise ValueError('Existing review evidence requires an explicit revision: '
                                 + ', '.join(sorted(collisions)))
            for row in rows:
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
