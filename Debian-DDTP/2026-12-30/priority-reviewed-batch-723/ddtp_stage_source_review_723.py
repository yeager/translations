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
 'librime-plugin-charcode': (
  'Teckenkodningsinsticksmodul för Rime Input Method Engine',
  ' RIME är en förkortning av Rime Input Method Engine.\n .\n RIME är en lättviktig och utbyggbar motor för inmatningsmetoder som stöder\n olika scheman, däribland teckenbaserade metoder, romaniseringsbaserade\n metoder och metoder för kinesiska dialekter. Den kan sätta samman fraser och\n meningar på ett intelligent sätt och ge mycket noggrann utmatning av\n traditionell kinesiska. RIME:s plattformsoberoende kärnbibliotek är skrivet i\n C++ och kan fungera konsekvent på olika plattformar med operativsystemspecifika\n anpassningslager.\n .\n Detta paket tillhandahåller charcode-insticksmodulen för RIME. Den kan\n användas för översättning av kodpunkter och filtrering av teckenuppsättningar.',
  'Compared RIME input schemes, platform wrappers and charcode filtering.'),
 'cwdaemon': (
  'Morsetjänst för parallell- eller serieporten',
  ' Cwdaemon är en liten bakgrundstjänst som använder datorns parallell- eller\n serieport och en enkel transistorswitch för att sända morsekod till en\n sändare utifrån ett textmeddelande som skickas till tjänsten via UDP på\n internet.',
  'Compared serial/parallel ports, transistor switch and UDP text input.'),
 'brz': (
  'Lättanvänt distribuerat versionshanteringssystem',
  ' Breezy är ett distribuerat versionshanteringssystem som utformats för att\n vara lättanvänt och intuitivt, kunna anpassas till många filformat och\n arbetsflöden, vara tillförlitligt och enkelt kunna utökas.\n .\n Breezy stöder formaten för både Git- och Bazaar-arkiv direkt vid installation.',
  'Compared distributed version control properties and Git/Bazaar formats.'),
 'libharfbuzz-vector0': (
  'Motor för OpenType-textformning (vektorbibliotek)',
  ' HarfBuzz är en implementation av OpenType Layout-motorn (layoutmotorn)\n och den skriftspecifika logiken (formningsmotorn).\n .\n Detta paket innehåller biblioteket för vektorutmatning av glyfkonturer.',
  'Compared layout, shaping logic and vector glyph outlines.'),
 'libgettextpo-dev': (
  'Bearbetning av PO-filer – statiska bibliotek och headerfiler',
  ' Detta paket innehåller utvecklingsfiler för biblioteket libgettextpo.',
  'Compared PO file processing and libgettextpo development files.'),
 'libkasten4controllers0': (
  'Styrenheter för Kasten-biblioteket för Okteta',
  ' Kasten är ett ramverk för att sätta samman program.\n .\n Detta paket tillhandahåller styrenhetsdelen av Kasten.',
  'Compared Kasten framework and controller component.'),
 'libkasten4core0': (
  'Kärnan i Kasten-biblioteket för Okteta',
  ' Kasten är ett ramverk för att sätta samman program.\n .\n Detta paket tillhandahåller kärndelen av Kasten.',
  'Compared Kasten framework and core component.'),
 'liblogback-java': (
  'Flexibelt loggningsbibliotek för Java',
  ' Logback är ett tillförlitligt, generellt, snabbt och flexibelt\n loggningsbibliotek för Java. Det är tänkt som en efterträdare till det\n populära projektet log4j.\n .\n Modulen logback-core lägger grunden för de två andra modulerna.\n .\n Modulen logback-classic kan liknas vid en betydligt förbättrad version av\n log4j. Dessutom implementerar logback-classic SLF4J-API:t direkt, så att du\n enkelt kan växla mellan logback och andra loggningssystem som log4j eller\n java.util.logging (JUL).\n .\n Modulen logback-access integreras med servletbehållare som Tomcat och Jetty\n för att tillhandahålla loggning av HTTP-åtkomst.',
  'Compared the three modules, SLF4J compatibility and HTTP access logging.'),
 'r-cran-s7': (
  'Objektorienterat system som är tänkt att efterträda S3 och S4',
  ' Ett nytt objektorienterat programmeringssystem som utformats för att\n efterträda S3 och S4. Det omfattar formell specifikation av klasser,\n generiska funktioner och metoder samt en begränsad form av multipel\n metoddispatch. Det har utformats och implementerats gemensamt av R\n Consortiums arbetsgrupp för objektorienterad programmering, som omfattar\n representanter från R-Core, Bioconductor, Posit/tidyverse och den bredare\n R-gemenskapen.',
  'Compared S3/S4 succession, formal specifications and multiple dispatch.'),
 'usbguard': (
  'Ramverk för regler om godkännande av USB-enheter (verktyg)',
  ' USBGuard är ett programramverk för att implementera regler för vilka\n slags USB-enheter som får godkännas och hur de får samverka med systemet.\n Det är ett verktyg för att tillåta USB-enheter enligt en lista.\n .\n Det hjälper till att skydda datorn mot otillåtna USB-enheter, så kallade\n BadUSB, genom grundläggande tillåtelse- och blockeringslistor baserade på\n enheternas attribut.',
  'Compared device authorization, use policies and attribute-based lists.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-723.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-723-') as tmp:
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
