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
TEXT = {'libhawtjni-runtime-java': ('Java-bibliotek för generering av JNI-kod', ' HawtJNI är en kodgenerator som skapar den JNI-kod som behövs för att\n implementera Javas nativa metoder. Den bygger på kodgeneratorn jnigen i\n projektet SWT Tools, som används för att generera all JNI-kod som driver\n Eclipse-plattformen.', 'Compared JNI code generation and native methods.'), 'libjansi-native-java': ('Java-bibliotek för ANSI-escape-sekvenser – nativ komponent', ' Jansi är ett litet Java-bibliotek som låter dig använda ANSI-escape-sekvenser\n för att formatera konsolutdata på alla plattformar.\n .\n jansi-native implementerar de nativa bibliotek som används av\n Jansi-projektet.', 'Distinguished native code from the Java component.'), 'r-cran-metafor': ('Paket för metaanalys i R', " En omfattande samling funktioner för att göra metaanalyser i R. Paketet\n innehåller funktioner för att beräkna olika effektstorlekar eller\n utfallsmått, anpassa modeller med lika, fasta, slumpmässiga och blandade\n effekter till sådana data, utföra moderator- och metaregressionsanalyser\n samt skapa olika slags metaanalytiska diagram, exempelvis skogsdiagram,\n trattdiagram, radiella diagram och diagram enligt L'Abbe, Baujat och\n GOSH samt bubbeldiagram. För metaanalyser av binomial- och persontidsdata\n finns även specialiserade metoder, däribland Mantel-Haenszel-metoden,\n Petos metod och lämpliga generaliserade linjära modeller med blandade\n effekter, såsom logistisk regression och Poissonregression med blandade\n effekter. Paketet kan också anpassa multivariata modeller och flernivåmodeller\n för metaanalys som tar hänsyn till beroende stickprovsfel och/eller sanna\n effekter, exempelvis vid studier med flera behandlingar eller utfall eller\n andra former av klustring. Det går också att göra nätverksmetaanalyser och\n metaanalyser som tar hänsyn till kända korrelationsstrukturer, exempelvis\n på grund av fylogenetiskt släktskap. En introduktion till paketet finns i\n Viechtbauer (2010) <doi:10.18637/jss.v036.i03>.", 'Compared effect models, plot types, methods and dependence structures.'), 'libsys-sigaction-perl': ('Perl-tillägg för enhetlig signalhantering', ' Sys::SigAction implementerar set_sig_handler(), som ställer in en\n signalhanterare och valfritt returnerar ett objekt som återställer\n hanteraren till dess tidigare värde när objektet lämnar sitt giltighetsområde.\n .\n Det finns också timeout_call(), som tar en tidsgräns och en kodreferens\n och kör koden med en tidsgräns via alarm.\n .\n Slutligen finns två hjälprutiner som ger signalnamnet från numret med\n sig_name() och signalnumret från namnet med sig_number().', 'Preserved all signal API names and scope behavior.'), 'libwraster6': ('Delade bibliotek för Window Makers rasteriserare', ' Detta bibliotek används för att bearbeta bilder och konvertera dem till\n ett format som kan visas via X-fönstersystemet. Läs headerfilen wraster.h\n för en överblick över vad som finns tillgängligt.', 'Corrected rasterizer and header file terminology.'), 'libecore-bin': ('Verktyg för EFL:s kärnabstraktionslager', ' Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller\n abstraktioner för hantering av timers, markeringar, Xdnd, händelseslingor\n och mycket annat. En stor del av Ecores funktionalitet implementeras i\n externa moduler.\n .\n Detta ingår i Enlightenment Foundation Libraries (EFL).\n .\n Detta paket innehåller verktyg för kodgenerering som används när man\n bygger EFL-program samt en binärfil för libproxy-abstraktion som används\n av ecore_con.', 'Compared Ecore abstractions and the two installed utilities.'), 'libevas1-engines-wayland': ('Evas-modul för Wayland-motorn', ' Evas är ett gränssnitt till en rityta för flera skärmsystem. Det kan rita\n kantutjämnad text, mjukt upp- och nedskalade bilder, alfablända objekt och\n mycket annat.\n .\n Det abstraherar skärmsystemets grafikegenskaper genom att tillhandahålla\n en rityta där grafiska objekt kan skapas, bearbetas och ändras. Via ett\n effektivt programmeringsgränssnitt hanterar det sedan renderingen på bästa\n sätt för den underliggande enheten för att minimera omritningar.\n .\n Detta ingår i Enlightenment Foundation Libraries (EFL).\n .\n Detta paket innehåller de Evas-motormoduler som hör till Wayland.', 'Preserved EFL and Wayland names and compared rendering behavior.'), 'python3-construct': ('Kraftfull deklarativ tolk och byggare för binärdata', ' Construct är ett Python-bibliotek för att tolka och bygga datastrukturer\n i binärt format eller textformat.\n .\n Det bygger på att datastrukturer definieras deklarativt i stället för med\n procedurkod. Mer komplexa konstruktioner sätts samman av en hierarki av\n enklare konstruktioner. Biblioteket vill göra tolkning rolig i stället för\n den huvudvärk det vanligen innebär.', 'Preserved Construct and translated both data formats and declarative design.')}


def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-738.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-738-') as tmp:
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
