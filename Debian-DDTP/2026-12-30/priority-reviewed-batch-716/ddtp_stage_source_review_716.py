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
 'libext2fs-dev': (
  'Filsystemsbibliotek för ext2/ext3/ext4 – headerfiler och statiska bibliotek',
  ' Filsystemen ext2, ext3 och ext4 är efterföljare till det ursprungliga\n ext-filsystemet (”extended”). De är de vanligaste filsystemstyperna för\n hårddiskar i Debian och andra Linuxsystem.\n .\n Detta paket innehåller utvecklingsmiljön för biblioteken ext2fs och e2p.',
  'Compared the ext family history and the ext2fs/e2p development files.'),
 'libprotobuf-dev': (
  'C++-bibliotek för protokollbuffertar (utvecklingsfiler) och proto-filer',
  ' Protokollbuffertar är en flexibel och effektiv mekanism för automatisk\n serialisering av strukturerade data. De liknar XML men är mindre, snabbare\n och enklare. Du definierar datastrukturen en gång och använder sedan\n särskilt genererad källkod för att enkelt skriva och läsa strukturerade\n data till och från olika dataströmmar i olika språk. Du kan även uppdatera\n datastrukturen utan att slå sönder distribuerade program som kompilerats\n mot det gamla formatet.\n .\n Google använder protokollbuffertar för nästan alla sina interna\n RPC-protokoll och filformat.\n .\n Detta paket innehåller headerfiler och statiska bibliotek för utveckling av\n C++-program. Filer med välkända proto-typer ingår.',
  'Compared serialization, compatibility and the C++ headers and proto files.'),
 'libopencv-highgui-dev': (
  'Utvecklingsfiler för libopencv-highgui410',
  ' Detta paket innehåller headerfiler och det statiska biblioteket som behövs\n för att kompilera program som använder OpenCV:s bibliotek för grafiska\n gränssnitt på hög nivå och mediein- och utmatning.\n .\n Open Computer Vision Library är en samling algoritmer och exempel på kod\n för olika problem inom datorseende. Biblioteket är kompatibelt med IPL\n (Intels Image Processing Library) och kan använda IPP (Intels Integrated\n Performance Primitives) för bättre prestanda om det finns tillgängligt.\n .\n OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt\n funktioner på hög nivå för videoinhämtning, bildbehandling och analys,\n strukturanalys, rörelseanalys och objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.',
  'Compared HighGUI, media I/O, IPL/IPP and the listed OpenCV functions.'),
 'python3-pygit2': (
  'Python-bindningar för libgit2 (Python 3-modul)',
  ' Modulen Pygit2 tillhandahåller Python-bindningar till det delade\n biblioteket libgit2. Libgit2 implementerar kärnan i Git. Pygit2 fungerar\n med CPython och PyPy.\n .\n Detta paket innehåller Python 3-modulen.',
  'Compared the libgit2 and Git relationship and Python implementations.'),
 'librsvg2-dev': (
  'SAX-baserat renderingsbibliotek för SVG-filer (utvecklingsfiler)',
  ' Biblioteket rsvg är en effektiv renderare för bilder i Scalable Vector\n Graphics-formatet (SVG).\n .\n Detta paket tillhandahåller de utvecklingsbibliotek och headerfiler som\n behövs för att utveckla med librsvg.',
  'Compared SVG rendering and the development dependencies.'),
 'r-cran-backports': (
  'Återimplementeringar av funktioner som införts sedan R 3.0.0',
  ' Funktioner som införts eller ändrats sedan R 3.0.0 har återimplementerats\n i detta paket. Funktionerna exporteras villkorligt så att R kan välja den\n återimplementerade funktionen eller motsvarande basfunktion om den finns.\n Paketutvecklare kan använda nya funktioner eller argument genom att välja\n att importera specifika återimplementeringar för att stödja äldre installationer.',
  'Compared conditional exports and support for older R installations.'),
 'zynaddsubfx-data': (
  'Programvarusynt i realtid för Linux (data)',
  ' En programvarusynt i realtid för Linux och Windows med många funktioner,\n bland annat polyfoni samt stöd för flera klanger och mikrotoner. Vissa\n parametrar kan varieras slumpmässigt, vilket ger varma ljud som hos\n analoga syntar. Den har också system- och insert-effekter samt mycket mer.\n .\n Detta paket innehåller de arkitekturoberoende filerna.',
  'Compared synthesis features, effects and architecture-independent data.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-716.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-716-') as tmp:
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
