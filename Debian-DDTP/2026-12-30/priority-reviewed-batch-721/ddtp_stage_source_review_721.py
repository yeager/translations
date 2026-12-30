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
 'rime-essay': (
  'Förvald vokabulär och språkmodell för Rime Input Method Engine',
  ' RIME är en förkortning av Rime Input Method Engine.\n .\n RIME är en lättviktig och utbyggbar motor för inmatningsmetoder som stöder\n olika scheman, däribland teckenbaserade metoder, romaniseringsbaserade\n metoder och metoder för kinesiska dialekter. Den kan sätta samman fraser och\n meningar intelligent och ge mycket noggrann utmatning av traditionell\n kinesiska. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och kan\n fungera konsekvent på olika plattformar med operativsystemspecifika skal.\n .\n Detta paket tillhandahåller RIME:s förvalda vokabulär och språkmodelldata.',
  'Compared RIME input schemes and preset vocabulary and language model data.'),
 'libsfdo0': (
  'Bibliotek som implementerar vissa av freedesktop.org:s specifikationer',
  ' En samling bibliotek som implementerar några av freedesktop.org:s\n specifikationer.\n .\n Detta paket innehåller de delade C-biblioteken.',
  'Compared specification implementations and shared C libraries.'),
 'r-cran-xml2': (
  'Tolkar XML',
  ' Bindningar till libxml2 för arbete med XML-data via ett enkelt och\n enhetligt gränssnitt baserat på XPath-uttryck. Det stöder även validering mot\n XML-scheman. För XSLT-transformeringar, se paketet xslt.',
  'Compared libxml2 bindings, XPath, schema validation and xslt reference.'),
 'prerex': (
  'Redigerare för kursförkunskapsscheman för LaTeX/TikZ',
  ' prerex är en redigerare för att skapa estetiskt tilltalande scheman över\n kursförkunskaper med LaTeX-paketet TikZ.\n .\n Redigeraren stöder att lägga till, ta bort, klippa ut, klistra in och\n redigera diagramelement samt att flytta en lista med angivna element eller\n hela diagrammet. Det redigerade diagrammet kan sparas, bearbetas på nytt och\n visas i en PDF-visare utan att redigeraren avslutas.\n .\n Scheman över kursförkunskaper hjälper studenter att enkelt se vilka\n förkunskapskrav, samtidiga kurskrav och rekommenderade förkunskaper de har\n för en viss kurs, liksom kursernas tidsluckor. De framhäver också de kurser\n som krävs för en examen.\n .\n prerex används av institutioner vid flera universitet, däribland Queen’s\n University och Suffolk University.',
  'Compared diagram editing, prerequisites, corequisites and degree requirements.'),
 'cd-discid': (
  'Verktyg för CD-identifierare i CDDB',
  ' För att göra CDDB-frågor över internet måste du känna till DiscID för den\n cd-skiva du frågar om. cd-discid ger dig den informationen. Det skriver ut\n skivans ID, antalet spår, bildruteoffset för alla spår och cd-skivans totala\n längd i sekunder på en rad med blanksteg som avgränsare. cd-discid utformades\n som ett bakgrundsverktyg för cdgrab (numera abcde) men fungerar självständigt.',
  'Compared DiscID, output fields and cdgrab/abcde relationship.'),
 'azure-cli': (
  'Kommandoradsgränssnitt för Azure (CLI)',
  ' Azures kommandoradsgränssnitt (CLI) är Microsofts plattformsoberoende\n kommandoradsmiljö för att hantera Azure-resurser. Azure CLI är utformat för\n att vara lätt att lära sig och komma igång med, men kraftfullt nog för att\n skapa egna automatiseringar som använder Azure-resurser.\n .\n Detta paket tillhandahåller det körbara programmet az och komplettering i\n bash.',
  'Compared cross-platform CLI, automation and az/bash completion.'),
 'libjs-jquery-jstree': (
  'jQuery-insticksmodul med interaktiva träd',
  ' jsTree är en jQuery-insticksmodul som tillhandahåller interaktiva träd för\n webbsidor. jsTree är enkelt att utöka, anpassa med teman och konfigurera.\n Det stöder HTML och JSON som datakällor samt inläsning med AJAX.',
  'Compared extensibility, theming, configuration and data sources.'),
 'libhwy-dev': (
  'Effektiva SIMD-gränssnitt med portabel prestanda (utvecklingsfiler)',
  ' Detta bibliotek tillhandahåller typsäkra omslag som är portabla på\n källkodsnivå runt befintliga plattformsspecifika inbyggda funktioner. Det\n är utformat för enkelhet, tillförlitlig effektivitet över plattformar och\n omedelbar användbarhet med aktuella kompilatorer.\n .\n Detta paket installerar utvecklingsfilerna för Highway.',
  'Compared type-safe portable wrappers over platform intrinsics and Highway files.'),
 'adminer': (
  'Webbaserat verktyg för databasadministration',
  ' Adminer (tidigare phpMinAdmin) är ett fullfjädrat databasverktyg skrivet i\n PHP. Till skillnad från phpMyAdmin är det ett resurssnålt program med följande\n prioriteringar i ordning: säkerhet, användarupplevelse, prestanda,\n funktionsutbud och storlek.',
  'Compared PHP, phpMyAdmin contrast and ordered design priorities.'),
 'firefox-esr-l10n-zh-tw': (
  'Kinesiskt språkpaket (Taiwan) för Firefox ESR',
  ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbprogramteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till kinesiska\n (Taiwan).',
  'Compared browser description and Taiwan Chinese locale.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-721.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-721-') as tmp:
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
