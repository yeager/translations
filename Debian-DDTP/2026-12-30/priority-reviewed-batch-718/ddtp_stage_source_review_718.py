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
 'r-cran-rcpparmadillo': (
  'GNU R-paket för C++-biblioteket Armadillo för linjär algebra',
  ' Armadillo är ett C++-bibliotek för linjär algebra som använder mallar och\n eftersträvar en god balans mellan hastighet och enkel användning. Det har\n syntax och funktioner på hög nivå som avsiktligt liknar Matlabs. Det är\n användbart för algoritmutveckling direkt i C++ eller för att snabbt\n överföra forskningskod till produktionsmiljöer. Det tillhandahåller\n effektiva klasser för vektorer, matriser och kuber, med stöd för täta och\n glesa matriser. Heltal, flyttal och komplexa tal stöds. En avancerad\n uttrycksutvärderare, baserad på mallmetaprogrammering, kombinerar\n automatiskt flera operationer för ökad hastighet och effektivitet.\n Dynamisk utvärdering väljer automatiskt optimala kodvägar utifrån de\n matrisstrukturer som upptäcks. Matrisdekompositioner tillhandahålls genom\n integration med LAPACK eller någon av dess snabba, direkt utbytbara\n ersättare, såsom MKL eller OpenBLAS. Biblioteket kan automatiskt använda\n flertrådning med OpenMP för att snabba upp beräkningskrävande operationer.\n .\n Paketet RcppArmadillo innehåller headerfilerna från biblioteket Armadillo.\n Användare behöver inte installera Armadillo för att använda RcppArmadillo.\n Från version 15.0.0 krävs minst C++14 vid kompilering.\n .\n Från version 7.800.0 licensieras Armadillo under Apache License 2. Tidigare\n versioner licensierades under MPL 2.0 från version 3.800.0 och dessförinnan\n under LGPL-3. RcppArmadillo, som är Rcpp-bindningarna till Armadillo, har\n GNU GPL version 2 eller senare, liksom resten av Rcpp.',
  'Compared template linear algebra features, LAPACK/OpenMP and license history.'),
 'fonts-gfs-solomos': (
  'Lutande typsnitt för antik grekiska',
  ' Vid mitten av 1800-talet infördes ett kursivt typsnitt med många\n kalligrafiska drag i grekiskt boktryck. Ursprunget är okänt, men det kom\n nästan säkert från ett tyskt eller italienskt stilgjuteri. I det första\n stilprovet tryckt i Grekland av stämpelskäraren K. Miliadis (1850) listades\n typsnittet anonymt bland andra på 11 punkter. I Gr. Doumas odaterade prov\n förekom det som ”11pt Greek inclined”. Under större delen av seklets andra\n hälft användes det flitigt som kursiv stil för att framhäva ord, meningar\n eller utdrag. År 1889 fanns det också med som ”Greek inclined [9 & 12 pt]”\n i folioformatets stilprov från Anestis Konstantinidis förlags-, tryckeri-\n och stilgjuteriverksamhet.\n .\n Tecknens överdrivet kalligrafiska stil och de brant och obekvämt lutande\n versalerna föll dock ur bruk under 1900-talet. Typsnittet överlevde inte\n anpassningen till den mekaniska skärningen och gjutningen av typer.\n George D. Matthiopoulos har återskapat typsnittet digitalt som en del av\n vårt typografiska arv. Det ingår i GFS typsnittsbibliotek under namnet\n GFS Solomos, till minne av den store grekiske 1800-talspoeten Dionisios\n Solomos.',
  'Compared historical dates, names and the digital revival.'),
 'supertuxkart': (
  'Arkadracingspel i 3D med flera figurer, banor och spellägen',
  ' Gokart. Nitro. Action! SuperTuxKart är ett racingspel i arkadstil och 3D\n med öppen källkod och en mängd figurer, banor och spellägen. Målet är att\n skapa ett spel som är roligare än det är realistiskt och som ger en\n njutbar upplevelse för alla åldrar.\n .\n Upptäck en undervattensvärlds mysterier eller kör genom Val Verdes djungler\n och besök det berömda kakaotemplet. Tävla under jord eller i ett rymdskepp,\n genom lantlig jordbruksmark eller på en märklig främmande planet. Eller vila\n under palmerna på stranden och se de andra gokartarna köra om dig. Men ät\n inte bananerna! Se upp för bowlingklot, avloppspumpar, tuggummin och tårtor\n som motståndarna kastar.\n .\n Du kan köra ett enstaka lopp mot andra gokartar, tävla i någon av flera\n Grand Prix-serier, försöka slå rekordet på egen hand i tidtagningstävlingar,\n spela stridsläge mot datorn eller dina vänner och mycket mer. För en större\n utmaning kan du tävla på nätet mot spelare från hela världen och visa hur\n skicklig du är på att köra.',
  'Compared race modes, settings and thrown items.'),
 'incus': (
  'Modern hanterare av containrar och virtuella maskiner – bakgrundstjänst',
  ' Incus är en modern hanterare av systemcontainrar, applikationscontainrar\n och virtuella maskiner. Den tillhandahåller en molnliknande miljö, skapar\n instanser från färdiga avbilder eller valfritt Docker-register (OCI) och\n erbjuder många funktioner, bland annat möjligheten att sömlöst samla\n servrar i ett kluster.\n .\n Den stöder flera olika lokala och fjärranslutna lagringsalternativ,\n traditionella eller helt distribuerade nätverk och de vanligaste\n molnfunktionerna, inklusive ett fullständigt REST-API och integrationer\n med vanliga verktyg som Ansible, Terraform/OpenTofu, Packer och Kubernetes\n Cluster API.\n .\n Detta metapaket installerar allt som behövs för att köra systemcontainrar,\n applikationscontainrar (Docker/OCI) och virtuella maskiner. Endast amd64,\n arm64, ppc64el och s390x stöds som värdarkitekturer för virtuella maskiner.',
  'Compared container types, storage, integrations and supported VM host architectures.'),
 'libmail-authenticationresults-perl': (
  'Objektorienterade Authentication-Results-huvuden',
  ' Mail::AuthenticationResults tillhandahåller en tolk som hanterar de flesta\n varianter av Authentication-Results-huvuden som förekommer, men den följer\n ännu inte RFC 7601 fullständigt.\n .\n Skillnader mot RFC 7601\n .\n Nyckel/värde-par i avsnittet authserv-id tolkas när de förekommer. Det\n strider mot RFC:n men har observerats i huvuden som lagts till av Yahoo!.\n .\n Kommentarer som läggs till mellan nyckel/värde-par placeras efter dem i\n datastrukturerna och vid omvandling till text.',
  'Compared RFC deviations, authserv-id and comment placement.'),
 'libhttp-headers-fast-perl': (
  'Snabbare implementation av HTTP::Headers',
  ' HTTP::Headers::Fast är en Perl-klass för att tolka och skriva HTTP-huvuden.\n .\n Den tillhandahåller samma gränssnitt som HTTP::Headers men har en snabbare\n implementation.',
  'Compared parsing, writing and interface compatibility.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-718.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-718-') as tmp:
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
