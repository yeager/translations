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
TEXT = {'libxmu-headers': ('Headerfiler för X11:s hjälpbibliotek', ' libXmu och libXmuu är hjälpbibliotek med diverse funktioner som gör det\n enklare för utvecklare av X-bibliotek att använda gemensamma funktioner.\n Paketet innehåller headerfiler för båda biblioteken, eftersom libXmuu är\n en delmängd av libXmu, och är ett beroende för båda. Mer information finns\n i libxmu-dev eller libxmuu-dev.\n .\n Mer information om X.Org finns på\n <URL:http://www.X.org>\n .\n Modulen finns på\n git://anongit.freedesktop.org/git/xorg/lib/libXmu', 'Preserved subset relationship and library names.'), 'libxkbfile-dev': ('Bibliotek för hantering av X11-tangentbordsfiler (utvecklingsfiler)', ' libxkbfile tillhandahåller ett gränssnitt för att läsa och bearbeta\n beskrivningsfiler för XKB, X11:s tangentbordskonfigurationstillägg.\n .\n Paketet innehåller headerfilerna för biblioteket i libxkbfile1.\n För den som inte utvecklar program är paketet troligen av liten nytta.\n .\n Mer information om X.Org finns på\n <URL:http://www.X.org>\n .\n Modulen finns på\n git://anongit.freedesktop.org/git/xorg/lib/libxkbfile', 'Corrected development header terminology.'), 'libuniversal-moniker-perl': ('Metoder för att visa lämpligare namn på Perl-moduler och klasser', ' Klassnamn i Perl låter ofta illa när de uttalas och ser inte heller bra\n ut i löpande text. Därför brukar modulernas författare säga till exempel\n "kund" eller "varukorg" när de syftar på\n "My::Site::User::Customer" eller "My::Site::Shop::Basket". De ville att\n klasserna själva skulle veta vad de helst ville kallas.\n .\n Modulen UNIVERSAL::moniker lägger till metoderna "moniker" och\n "plural_moniker" i "UNIVERSAL" och därmed i varje klass eller modul.', 'Preserved Perl identifiers and example class names.'), 'libcompress-raw-bzip2-perl': ('Lågnivågränssnitt till komprimeringsbiblioteket bzip2', ' Compress::Raw::Bzip2 tillhandahåller ett lågnivågränssnitt till\n komprimeringsbiblioteket bzip2 för Perl.\n .\n Vanligtvis behöver du inte använda det direkt. Moduler som\n IO::Compress::Bzip2 i paketet libio-compress-perl ger ett enklare\n gränssnitt på högre nivå för dina egna Perl-program.', 'Preserved module identifiers and corrected grammar.')}


def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-730.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status'] not in ('needs_check','correction_needs_check','compared')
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-730-') as tmp:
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
