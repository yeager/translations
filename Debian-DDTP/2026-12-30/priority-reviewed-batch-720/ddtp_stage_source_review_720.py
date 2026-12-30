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
 'jo': (
  'Kommandoradsverktyg för att skriva JSON från ett skal',
  ' jo skapar en JSON-sträng på standardutmatningen från ord som anges som\n argument eller läses från standardinmatningen. Det kan skapa både arrayer\n och objekt. Här är ett kort exempel:\n .\n  $ jo -p name=jo n=17 parser@0\n  {\n     "name": "jo",\n     "n": 17,\n     "parser": false\n  }',
  'Compared input sources, JSON output and preserved the command example.'),
 'lsp-plugins-ladspa': (
  'LSP (Linux Studio Plugins) – ljudinsticksmoduler för LADSPA',
  ' Linux Studio Plugins (LSP) tillhandahåller en samling ljudeffekter,\n syntar och ett urval ljudverktyg för musik- och ljudproduktion. Det erbjuder\n fristående JACK-klienter och integreras i insticksramverken LV2, CLAP,\n LADSPA, VST3 och VST2.\n .\n LSP tillhandahåller följande insticksmoduler:\n .\n Ljudeffekter: begränsare, dynamikprocessorer, expanderare, gate-effekter,\n grafiska equaliser, impulssvar, impulssvarsbaserat efterklangsljud,\n kompressorer, flerbandskompressorer, parametriska equaliser, fasdetektor,\n sidokedjestyrda flerbandskompressorer, sidokedjestyrda begränsare,\n sidokedjestyrda dynamikprocessorer, sidokedjestyrda expanderare,\n sidokedjestyrda gate-effekter, sidokedjestyrda kompressorer, korta ekon,\n fördröjningskompensatorer och utlösare.\n .\n Syntar: samplare och multisamplare.\n .\n Verktyg: latensmätare, oscillatorer, profilerare, spektrumanalysatorer\n och MIDI-utlösare.\n .\n Detta paket tillhandahåller LADSPA-insticksmodulerna.',
  'Compared plugin frameworks and each audio effect and tool.'),
 'kdf': (
  'Verktyg för diskinformation',
  ' KDiskFree visar information om hårddiskar och andra lagringsenheter,\n inklusive hur mycket ledigt utrymme som finns. Det kan också montera och\n avmontera lagringsenheter samt visa dem i filhanteraren.\n .\n KwikDisk är en ikon i systembrickan som ger enkel åtkomst till funktionerna\n i KDiskFree.\n .\n Detta paket ingår i verktygsmodulen i KDE Applications.',
  'Compared storage actions and the KwikDisk tray icon.'),
 'libopencv-videostab-dev': (
  'Utvecklingsfiler för libopencv-videostab410',
  ' Detta paket innehåller de headerfiler och det statiska bibliotek som\n behövs för att kompilera program som använder OpenCV:s (Open Computer\n Vision) bibliotek för videostabilisering.\n .\n Open Computer Vision Library är en samling algoritmer och exempel på kod\n för olika problem inom datorseende. Biblioteket är kompatibelt med IPL\n (Intels Image Processing Library) och kan använda IPP (Intels Integrated\n Performance Primitives) för bättre prestanda om det finns tillgängligt.\n .\n OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt\n funktioner på hög nivå för videoinhämtning, bildbehandling och analys,\n strukturanalys, rörelseanalys och objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.',
  'Compared the video stabilization development files and OpenCV feature list.'),
 'libpassim1': (
  'Bibliotek för den lokala cachningsservern Passim',
  ' Passim används för att cachelagra små filer, till exempel från ett CDN,\n så att de kan delas med andra klienter i det lokala nätverket som annars\n skulle hämta samma filer.\n .\n Detta paket tillhandahåller biblioteket som program använder för att\n kommunicera med programvaran Passim.',
  'Compared local caching and the application interface library.'),
 'pbuilder': (
  'Personligt paketbyggarverktyg för Debianpaket',
  ' pbuilder skapar ett chroot-system och bygger ett paket inuti dess rot.\n Det är ett utmärkt sätt att kontrollera att ett paket har korrekta\n byggberoenden. Det använder apt i stor utsträckning, så en lokal spegel\n eller en snabb anslutning till en Debian-spegel är önskvärd men inte\n nödvändig.\n .\n ”pbuilder create” använder debootstrap för att skapa en chroot-avbild.\n .\n ”pbuilder update” uppdaterar avbilden till det aktuella tillståndet i\n testing, unstable eller den valda utgåvan.\n .\n ”pbuilder build” tar en *.dsc-fil och bygger ett binärpaket i chroot-miljön.\n .\n pdebuild är ett omslagsprogram för Debianutvecklare som låter dem köra\n pbuilder som en vanlig användare, precis som ”debuild”.',
  'Compared create/update/build commands, dependencies and pdebuild.'),
 'tealdeer': (
  'Förenklade, exempelbaserade och gemenskapsdrivna manualsidor',
  ' tealdeer är en mycket snabb kommandoradsimplementation av tldr, de\n gemensamt underhållna lathundarna för konsolkommandon.\n .\n Det körbara programmet heter tldr.',
  'Compared the tldr command name and community-maintained cheatsheets.'),
 'harvid': (
  'HTTP-videoserver för Ardour',
  ' Harvid är en HTTP-server som effektivt extraherar, cachelagrar och\n tillhandahåller stillbilder från videofiler.\n .\n Den avkodar med bildrutenoggrannhet och används främst som bakgrundstjänst\n och sekundärt cacheminne för rendering av videotidslinjen i Ardour.\n .\n Harvid använder ffmpeg/libav och stöder ett stort antal videokodekar och\n format.',
  'Compared frame-accurate decoding and the Ardour rendering backend.'),
 'mate-sensors-applet-common': (
  'Visa hårdvarusensorernas värden i MATE-panelen (gemensamma filer)',
  ' MATE Sensors Applet är ett panelprogram för MATE som visar värden från\n hårdvarusensorer, däribland temperaturer, fläktvarvtal och spänningar.\n .\n Detta paket innehåller de arkitekturoberoende filerna.',
  'Compared sensor readings and architecture-independent files.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-720.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-720-') as tmp:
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
