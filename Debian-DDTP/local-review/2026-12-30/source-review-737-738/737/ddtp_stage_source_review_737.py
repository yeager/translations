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
TEXT = {'libfuzzy2': ('Rekursiv styckevis hashning (bibliotek)', ' ssdeep är ett verktyg för att rekursivt beräkna och jämföra kontextstyrd\n styckevis hashning, även kallad fuzzy hashing.\n .\n Fuzzy hashing är en metod för att jämföra filer som liknar varandra men\n inte är identiska. Verktyget kan jämföra filer som vanlig hashning med\n exempelvis md5sum eller sha1sum, men hittar också liknande filer med små\n skillnader.\n .\n Det kan till exempel identifiera ändrade versioner av kända filer även\n när data har lagts till, ändrats eller tagits bort i de nya filerna.\n .\n Detta paket innehåller biblioteket.', 'Compared the hashing method and its file-similarity examples.'), 'python3-miniupnpc': ('Python 3-bindningar till det lilla klientbiblioteket för UPnP IGD', ' UPnP-protokollet stöds av de flesta ADSL- och kabelroutrar i hemmen samt\n av Microsoft Windows 2K/XP. MiniUPnP-projektets mål är att tillhandahålla\n en fri programvarulösning som stöder protokollets del för ”Internet\n Gateway Device”. UPnP-protokollet för MediaServer/MediaRenderer blir också\n mycket populärt.\n .\n Miniupnpc eftersträvar ett så enkelt och litet bibliotek som möjligt utan\n beroenden till andra bibliotek, exempelvis XML-tolkar eller\n HTTP-implementationer. All kod är skriven i ren ANSI C. Vid kompilering\n på en x86-dator är klientbiblioteket för miniupnp mindre än 15 kB. Som\n jämförelse är exempelprogrammet upnpc omkring 20 kB. Miniupnp-demonen är\n mycket mindre än andra IGD-demoner och passar därför väl på enheter med\n lite minne.\n .\n Detta paket innehåller Python 3-bindningarna.', 'Compared protocol names, dependencies, sizes and Python bindings.'), 'libsafe-isa-perl': ('Modul för säkra anrop till isa och liknande metoder', ' Perl tillåter att en subrutinreferens eller ett metodnamn ges till\n operatorn -> vid ett metodanrop, och en subrutin kräver inte att objektet\n som anropet gäller faktiskt är ett objekt. Safe::Isa kan användas för att\n skapa säkra versioner av isa, can, does och DOES med en subrutinreferens\n som bara försöker anropa metoden om den används på ett objekt.', 'Preserved Perl method names and described the object check.'), 'libtest-simple-perl': ('Grundläggande verktyg för att skriva tester i Perl', ' Test::Simple är en mycket enkel modul för att skriva tester för bland\n annat CPAN-moduler.\n .\n Modulen ingår redan i Perls kärndistribution, så detta paket behövs bara\n när nyare funktioner eller felrättningar krävs.', 'Preserved Test::Simple and the core distribution distinction.'), 'libclass-trigger-perl': ('Mixinklass för att lägga till och anropa ärvbara utlösare', ' Class::Trigger är en mixinklass för att lägga till och anropa utlösare\n (krokar) vid de punkter du anger i din klass.\n .\n Class::Trigger låter dig ange valfritt antal subrutiner som utlöses varje\n gång något händer i koden, till exempel när ett fulltextsökningsindex\n uppdateras efter INSERT-, UPDATE- eller DELETE-frågor.', 'Preserved the class name and database operation names.'), 'libxres-dev': ('Bibliotek för X11:s resurstillägg (utvecklingsfiler)', ' libXRes tillhandahåller ett klientgränssnitt i X Window System till\n resurstillägget i X-protokollet.\n .\n Resurstillägget låter X-klienter se och övervaka hur olika klienter\n använder X-resurser, exempelvis pixmappar.\n .\n Detta paket innehåller headerfilerna för biblioteket i libxres1. För den\n som inte utvecklar program är paketet troligen av liten nytta.\n .\n Mer information om X.Org finns på\n <URL:http://www.X.org>\n .\n Modulen finns på\n git://anongit.freedesktop.org/git/xorg/lib/libXRes', 'Compared X resource usage and development headers.'), 'libdbix-simple-perl': ('Perl-modul med ett enklare gränssnitt till DBI', ' DBIx::Simple ger ett förenklat gränssnitt till DBI, Perls kraftfulla\n databasgränssnitt och de facto-standard. Modulen är avsedd för snabb\n utveckling och enkelt underhåll av koden. En enda metod förbereder och\n kör frågorna, och resultatobjektet, som omsluter satshandtaget, erbjuder\n enkel radvis iteration och metoder för att läsa in alla rader på en gång.\n .\n Frågemetoden returnerar antingen ett resultatobjekt eller ett\n platshållarobjekt. Platshållarobjektet returnerar undef eller en tom lista\n för alla metoder och blir falskt i boolesk kontext. Det låter dig skjuta\n upp eller hoppa över felkontroll, men gör det också enkelt att kontrollera\n fel direkt.', 'Compared statement handles, row retrieval and dummy objects.'), 'libany-uri-escape-perl': ('Modul som föredrar URI::Escape::XS framför URI::Escape', ' URI::Escape är bra, men URI::Escape::XS är snabbare. Any::URI::Escape\n laddar URI::Escape::XS och importerar de två vanligaste metoderna om XS\n är installerat.', 'Preserved all Perl module names.'), 'liblockfile-simple-perl': ('Perl-modul för enkel rådgivande fillåsning', ' Tillägget LockFile::Simple ger enkel rådgivande fillåsning, vilket innebär\n att program som vill låsa samma filer måste samarbeta.\n .\n Det är avsett för enkla snabbskrivna skript eller mer utvecklade program\n som behöver ett enkelt låssystem med rimliga möjligheter till\n konfigurering.', 'Compared advisory locking and preserved the module name.'), 'libdevice-serialport-perl': ('Emulering av Win32::SerialPort för Linux/POSIX', ' Device::SerialPort tillhandahåller ett objektbaserat användargränssnitt\n som i huvudsak är identiskt med gränssnittet i Win32::SerialPort. Det ger\n åtkomst till systemets serieport på enhetsnivå.\n .\n Dessutom ingår modemtest, ett verktyg för att undersöka modemet med\n Device::SerialPort.', 'Preserved the two serial-port module names.')}


def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-737.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-737-') as tmp:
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
