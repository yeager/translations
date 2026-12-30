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
 'transmission-common': (
  'Lättviktig BitTorrent-klient (gemensamma filer)',
  ' Transmission är en uppsättning lättviktiga BitTorrent-klienter med grafiskt\n gränssnitt, kommandoradsgränssnitt eller i form av en demon. Alla har ett\n enkelt och intuitivt gränssnitt ovanpå en effektiv plattformsoberoende\n bakände.\n .\n Detta paket innehåller de gemensamma filerna för de olika versionerna av\n Transmission.',
  'Compared the three client forms and the common-file package.'),
 'protobuf-compiler': (
  'Kompilator för definitionsfiler till protokollbuffertar',
  ' Protokollbuffertar är en flexibel och effektiv mekanism för automatisk\n serialisering av strukturerade data. De liknar XML men är mindre, snabbare\n och enklare. Du definierar datastrukturen en gång och använder sedan\n särskilt genererad källkod för att enkelt skriva och läsa strukturerade\n data till och från olika dataströmmar i olika språk. Du kan även uppdatera\n datastrukturen utan att slå sönder distribuerade program som kompilerats\n mot det gamla formatet.\n .\n Google använder protokollbuffertar för nästan alla sina interna\n RPC-protokoll och filformat.\n .\n Detta paket innehåller kompilatorn som översätter .proto-filer med\n definitionerna till språkbindningar för de språk som stöds.',
  'Compared serialization, format evolution and .proto language bindings.'),
 'libopencv-flann-dev': (
  'Utvecklingsfiler för libopencv-flann410',
  ' Detta paket innehåller headerfilerna och det statiska biblioteket som\n behövs för att kompilera program som använder OpenCV:s bibliotek för\n klustring och sökning i flerdimensionella rum.\n .\n Open Computer Vision Library är en samling algoritmer och exempel på kod\n för olika problem inom datorseende. Biblioteket är kompatibelt med IPL\n (Intels Image Processing Library) och kan använda IPP (Intels Integrated\n Performance Primitives) för bättre prestanda om det finns tillgängligt.\n .\n OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt\n funktioner på hög nivå för videoinhämtning, bildbehandling och analys,\n strukturanalys, rörelseanalys och objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.',
  'Compared FLANN development files, IPL/IPP and the listed OpenCV functions.'),
 'scribus-data': (
  'Öppen sidlayout för skrivbordet – datafiler',
  ' Scribus är ett sidlayoutprogram med öppen källkod för skrivbordet, med\n målet att skapa resultat av kommersiell kvalitet i PDF och PostScript.\n .\n Scribus kan användas för många uppgifter, från broschyrer till tidningar,\n tidskrifter, nyhetsbrev, affischer och teknisk dokumentation.\n .\n Scribus stöder professionella funktioner för sidlayout, som CMYK-färg och\n färghantering för skärmkorrektur inför färgutskrift av hög kvalitet. Det\n har flexibla alternativ för PDF-skapande, import och export av inkapslad\n PostScript och skapande av fyrfärgsseparationer. EPS/PS och SVG kan\n importeras som inbyggd vektorgrafik. Via FreeType stöds Unicode-text,\n inklusive skriftsystem från höger till vänster som arabiska och hebreiska.\n Bildformat som kan placeras i Scribus omfattar PDF, inkapslad PostScript\n (EPS), TIFF, JPEG, PNG, XPixMap (XPM) och alla bitmappsformat som Qt5 stöder.\n .\n Detta paket innehåller de arkitekturoberoende filerna.',
  'Compared output formats, color separation, text support and image formats.'),
 'libccolamd3': (
  'Bibliotek för approximativ kolumnordning med begränsningar för glesa matriser',
  ' SuiteSparse är en samling bibliotek för beräkningar med glesa matriser.\n .\n Biblioteket CCOLAMD implementerar algoritmen Constrained COLumn\n Approximate Minimum Degree ordering. Det beräknar en permutationsvektor P\n så att LU-faktoriseringen av A (:,P) tenderar att bli glesare än den av A.\n Cholesky-faktoriseringen av (A (:,P))\'*(A (:,P)) tenderar också att bli\n glesare än den av A\'*A.',
  'Compared the CCOLAMD algorithm and preserved the matrix expressions.'),
 'libopencv-imgproc-dev': (
  'Utvecklingsfiler för libopencv-imgproc410',
  ' Detta paket innehåller headerfiler och det statiska biblioteket som behövs\n för att kompilera program som använder OpenCV:s bildbehandlingsbibliotek.\n .\n Open Computer Vision Library är en samling algoritmer och exempel på kod\n för olika problem inom datorseende. Biblioteket är kompatibelt med IPL\n (Intels Image Processing Library) och kan använda IPP (Intels Integrated\n Performance Primitives) för bättre prestanda om det finns tillgängligt.\n .\n OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt\n funktioner på hög nivå för videoinhämtning, bildbehandling och analys,\n strukturanalys, rörelseanalys och objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.',
  'Compared the image-processing development files and OpenCV capabilities.'),
 'libxom-java': (
  'Ny XML-objektmodell för Java',
  ' XOM(tm) är en ny XML-objektmodell. Det är ett trädbaserat API med öppen\n källkod (LGPL) för att bearbeta XML med Java. Målen är korrekthet, enkelhet\n och prestanda, i den ordningen.\n .\n XOM är lätt att lära sig och använda. Om du redan känner till XML bör du\n snabbt kunna komma igång med XOM.\n .\n XOM är det enda XML-API:t som inte kompromissar med korrektheten. Det\n accepterar och låter dig skapa endast namnrymdskorrekta XML-dokument. Det\n är faktiskt striktare än så och garanterar att alla dokument kan\n konverteras fram och tillbaka och har väldefinierade XML-informationsmängder.\n XOM hanterar XML så att du kan fokusera på programmets unika värde och lita\n på att XOM hanterar XML korrekt.',
  'Compared namespace well-formedness, round trips, infosets and license.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-715.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-715-') as tmp:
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
