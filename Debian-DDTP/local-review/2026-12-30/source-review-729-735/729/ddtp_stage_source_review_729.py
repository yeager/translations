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
 'libjs-bootswatch': (
  'Teman för Twitter Bootstrap',
  ' Bootswatch är en samling fria teman för Bootstrap. Varje tema består av\n två LESS-filer. variables.less, som ingår som standard i Bootstrap, gör\n att du kan anpassa dessa inställningar. bootswatch.less inför mer\n omfattande strukturella ändringar.',
  'Compared LESS files and their distinct purposes.'),
 'r-cran-testit': (
  'Enkelt paket för att testa R-paket',
  ' Ett minimalt testverktyg utan beroenden för R-paket. Skriv tester som\n enkla R-uttryck som returnerar TRUE. Använd assert() för påståenden med\n informativa felmeddelanden om de misslyckas, has_error(), has_warning()\n och has_message() för att testa villkor samt test_pkg() för att köra alla\n tester med full åtkomst till interna funktioner som inte exporteras.\n Ögonblicksbildstester via Markdown-filer stöds också.',
  'Compared assertion helpers, internal access and Markdown snapshots.'),
 'r-cran-progressr': (
  'Enhetligt och inkluderande API för förloppsuppdateringar',
  ' Ett minimalt, enhetligt API som låter skript och paket rapportera\n förlopp varifrån som helst, även vid parallell bearbetning. Paketet är\n utformat så att utvecklaren kan fokusera på vad som ska rapporteras utan\n att behöva tänka på hur det ska visas. Slutanvändaren styr helt hur, var\n och när uppdateringarna visas, till exempel i terminalen med\n utils::txtProgressBar() och cli::cli_progress_bar(), i ett grafiskt\n gränssnitt med utils::winProgressBar(), tcltk::tkProgressBar() eller\n shiny::withProgress(), via högtalarna med beepr::beep() eller via storleken\n på en fil i filsystemet. Vem som helst kan lägga till egna hanterare för\n förloppsuppdateringar. Paketet progressr använder R:s ramverk för villkor\n för att signalera uppdaterat förlopp. Därför kan förlopp rapporteras från\n nästan var som helst i R, till exempel från vanliga for- och while-loopar\n och från API:er för map-reduce som familjen lapply(), purrr, plyr och\n foreach. Det fungerar också med parallell bearbetning via ramverket future,\n till exempel ”lapply(...) |> futurize()” och ”purrr::map(...) |> futurize()”,\n som internt använder future.apply::future_lapply() och\n furrr::future_map(). Paketet är kompatibelt med Shiny-program.',
  'Compared progress rendering, condition signaling and parallel API identifiers.'),
 'gir1.2-clutter-1.0': (
  'GObject-introspektionsdata för biblioteket Clutter 1.0',
  ' Detta paket innehåller introspektionsdata för Clutters scengrafbibliotek.\n .\n De kan användas av paket som använder formatet GIRepository för att skapa\n dynamiska bindningar.',
  'Compared scene graph introspection and dynamic bindings.'),
 'r-cran-misc3d': (
  'Samling funktioner för 3D-diagram och rgl-baserade isoytor för GNU R',
  ' Detta CRAN-paket tillhandahåller en samling olika 3D-diagram, inklusive\n rgl-baserade isoytor:\n .\n  contour3d     Använder rgl för att återge isoytor eller tredimensionella\n                konturer som beräknats med marching cubes-algoritmen.\n .\n  image3d       En enkel tredimensionell motsvarighet till image() som med\n                rgl ritar punkter i ett tredimensionellt rutnät som\n                representerar värden i en tredimensionell array. Höga värden\n                antas ligga inuti och alfablandning gör yttre punkter mer\n                genomskinliga.\n .\n  lines3d       Ritar sammanhängande linjesegment i ett rgl-fönster.\n .\n  parametric3d  Ritar en yta med två parametrar i tre dimensioner i rgl.\n                Baserad på Mathematica-funktionen Param3D.\n .\n  slices3d      Använder tkrplot för en interaktiv snittvy av tredimensionella\n                eller fyrdimensionella volymdata, till exempel MRI-data.',
  'Compared all five plotting functions, algorithms and volume dimensions.'),
 'python3-flufl.i18n': (
  'API på hög nivå för internationalisering i Python (Python 3)',
  ' Detta paket tillhandahåller ett praktiskt API på hög nivå för att hantera\n internationaliserings- och översättningskontexter i Python-program. Det\n finns ett enkelt API för program med en enda kontext, såsom\n kommandoradsskript som bara behöver översätta till ett språk under hela\n körningen. Det finns också ett mer flexibelt men fortfarande praktiskt API\n för program med flera kontexter, såsom servrar som kan behöva växla\n språkkontext för olika uppgifter.',
  'Compared single-context and multi-context internationalization APIs.'),
 'firefox-esr-l10n-et': (
  'Estniskt språkpaket för Firefox ESR',
  ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbprogramteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till estniska.',
  'Compared browser description and Estonian locale.'),
 'firefox-esr-l10n-eu': (
  'Baskiskt språkpaket för Firefox ESR',
  ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbprogramteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till baskiska.',
  'Compared browser description and Basque locale.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-729.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status'] not in ('needs_check','correction_needs_check')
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-729-') as tmp:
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
