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
 'kwin-style-aurorae': (
  'Stilmotor för fönsterdekorationer i KWin, Aurorae',
  ' Aurorae är en tematiserbar fönsterdekoration för KWin.\n .\n Detta paket innehåller KWin-dekorationen och inställningsmodulerna.',
  'Compared the KWin decoration and settings modules.'),
 'libsndfile1-dev': (
  'Utvecklingsfiler för libsndfile, ett bibliotek för att läsa och skriva ljudfiler',
  ' libsndfile är ett bibliotek med C-rutiner för att läsa och skriva filer\n som innehåller samplade ljuddata.\n .\n Detta är utvecklingsversionen av libsndfile. Du behöver den bara om du\n tänker kompilera program som använder biblioteket.',
  'Compared sampled audio data and development library usage.'),
 'python3-python-multipart': (
  'Strömmande multipart-tolk för Python',
  ' Python-Multipart läser data som en webbläsare skickar när någon skickar\n ett formulär eller laddar upp en fil. Det hanterar begärandetypen\n multipart/form-data, application/x-www-form-urlencoded och\n application/octet-stream.\n .\n Det är en strömmande tolk. Begärandets innehåll matas till den i delar, och\n den rapporterar fält och filer så snart den hittar dem. Hela begärandet\n behöver därför aldrig lagras i minnet. Stora uppladdade filer flyttas till\n en tillfällig fil på disken.\n .\n Det driver filuppladdningar i Starlette och FastAPI.',
  'Compared streaming behavior, temporary files and exact MIME types.'),
 'plasma-discover-backend-snap': (
  'Discover för programhantering – Snap-bakände',
  ' Discover är en grafisk programhanterare för Plasma-arbetsytan. Den hjälper\n användare att enkelt och snabbt hitta program och annan programvara som\n de kan vilja installera.\n .\n Detta paket innehåller en bakände för Ubuntus paketeringssystem Core Snappy.',
  'Compared Discover, Plasma and Ubuntu Core Snappy.'),
 'glslang-tools': (
  'Kompilatorgränssnitt och validerare för OpenGL- och OpenGL ES-skuggor – verktyg',
  ' glslang är det officiella referensgränssnittet för kompilering av\n skuggspråken i OpenGL ES och OpenGL. Det tillämpar specifikationerna för\n språken strikt.\n .\n Detta paket innehåller valideringsverktygen.',
  'Compared reference compiler front end, shader languages and validators.'),
 'libreoffice-uiconfig-report-builder': (
  'Gränssnittsdata (”config”) för LibreOffice Report Builder',
  ' LibreOffice är en fullfjädrad kontorssvit som nästan direkt kan ersätta\n Microsoft(R) Office.\n .\n Detta paket innehåller intern ”konfiguration” för olika delar av\n användargränssnittet. Den är inte avsedd att redigeras. Den har delats ut i\n ett eget paket för att andra paket ska kunna bero på den.\n .\n Du behöver vanligtvis inte installera detta paket manuellt. Det bör i\n stället installeras som beroende till andra paket.',
  'Compared internal UI configuration and dependency-only installation.'),
 'python3-click-log': (
  'Loggningsintegration för Click – Python 3.x',
  ' Delvis för att Python:s loggningsmodul är så allmänt hållen saknar den\n lämpliga standardinställningar för kommandoradsprogram. Ibland vill man\n också erbjuda fler loggningsnivåer genom fler flaggor, och då växer\n mängden standardkod ytterligare. Här kommer click-log in.\n .\n Detta paket innehåller Python 3.x-modulen.',
  'Compared logging defaults, CLI options and Python version.'),
 'bacula-sd': (
  'Nätverksbaserad säkerhetskopiering – lagringsdemon',
  ' Bacula är en uppsättning program för att hantera säkerhetskopiering,\n återställning och verifiering av data över ett nätverk med datorer av olika\n slag.\n .\n Lagringsdemonen lagrar och återställer filattribut och data på fysiska\n medier. Den ansvarar alltså för att läsa och skriva säkerhetskopior.\n .\n Den körs på den dator som har åtkomst till säkerhetskopieringsenheten eller\n enheterna, vanligen en bandstation men även andra lagringsmedier, till\n exempel filer.',
  'Compared storage daemon responsibilities and backup media.'),
 'python3-netplan': (
  'Python-bindningar för deklarativ nätverkskonfiguration',
  ' Netplan läser YAML-filer med nätverkskonfiguration som skrivs av\n administratörer, installationsprogram, skapare av molnavbilder eller\n andra systeminstallationer. Tidigt under systemstarten skapar det sedan\n bakändesspecifika konfigurationsfiler i /run för att överlåta kontrollen av\n enheter till en viss nätverksdemon.\n .\n De bakändar som för närvarande stöds är networkd och NetworkManager.\n .\n Detta paket tillhandahåller CFFI-baserade Python-bindningar till\n libnetplan.',
  'Compared boot-time generation, /run, backends and CFFI bindings.'),
 'kdevelop-data': (
  'Datafiler för utvecklingsmiljön KDevelop',
  ' KDevelop är en fri integrerad utvecklingsmiljö med öppen källkod (IDE).\n Den erbjuder redigering, navigering och felsökning för flera programspråk\n samt integration med flera byggsystem och versionshanteringssystem genom\n sin insticksmodulbaserade arkitektur.\n .\n Detta paket innehåller arkitekturoberoende data för KDevelop.',
  'Compared IDE capabilities, plugin architecture and data files.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-725.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-725-') as tmp:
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
