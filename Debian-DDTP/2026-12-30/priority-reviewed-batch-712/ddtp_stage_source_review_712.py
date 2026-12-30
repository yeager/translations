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
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'libcmark0.30.2': (
  'Bibliotek för parsning och rendering av CommonMark',
  ' cmark är referensimplementeringen av CommonMark i C. CommonMark är en\n formaliserad version av Markdown-syntaxen med en specifikation.\n .\n cmark tolkar nästan lika snabbt som sundown och hoedown, men säkrare och\n med färre fel, ungefär tre gånger snabbare än discount och ungefär hundra\n gånger snabbare än kramdown och pandoc. Minnesanvändningen är i nivå med\n sundown och ungefär en tiondel av pandocs.\n .\n cmark kan generera HTML, groff man, LaTeX, CommonMark och ett eget\n XML-format.\n .\n Markdown är ett lättviktigt markeringsspråk med formatering i klartext.\n .\n Detta paket innehåller de delade biblioteken.',
  'Compared the reference implementation, relative performance, memory use and output formats.'),
 'vim': (
  'Vi IMproved – förbättrad vi-redigerare',
  ' Vim är en nästan kompatibel version av Unix-redigeraren Vi.\n .\n Många nya funktioner har lagts till, bland annat ångra i flera nivåer,\n syntaxmarkering, kommandoradshistorik, direkthjälp, filnamnskomplettering,\n blockoperationer, vikning av text och Unicode-stöd.\n .\n Detta paket innehåller en version av vim som kompilerats med en ganska\n vanlig uppsättning funktioner. Paketet innehåller ingen grafisk version av\n Vim. Se de andra vim-*-paketen om du behöver fler eller färre funktioner.',
  'Compared Vim features and the distinction between this package and GUI builds.'),
 'ibus-gtk3': (
  'Intelligent Input Bus – GTK3-stöd',
  ' IBus är en Intelligent Input Bus, ett nytt ramverk för inmatning i Linux.\n Det erbjuder ett fullfjädrat och användarvänligt gränssnitt för\n inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt utveckla\n inmatningsmetoder.\n .\n Detta paket innehåller GTK3-modulen för inmatningsmetoder.',
  'Compared the input framework, interface and GTK3 module with the source.'),
 'libkf6pty-data': (
  'Abstraktion för pseudoterminaler',
  ' Tillhandahåller grundfunktioner för att öppna och stänga ett par av\n pseudo-TTY:er, tilldela den styrande terminalen, registrera i utmp och\n ställa in olika terminalattribut.\n .\n Detta paket innehåller översättningarna.',
  'Compared pseudo-TTY operations, utmp and the translation package description.'),
 'libgarcon-1-0': (
  'Menyimplementation för Xfce enligt freedesktop.org',
  ' garcon är en menyimplementation som följer freedesktop.orgs\n Desktop Menu Specification.\n .\n Detta paket innehåller kärnbiblioteket och stödbiblioteket för GTK2.',
  'Compared the specification name and both libraries.'),
 'webp-pixbuf-loader': (
  'GdkPixbuf-inläsare för bildformatet WebP',
  ' webp-pixbuf-loader integrerar libwebp-biblioteket i GDK:s ramverk för\n bildbehandling så att GDK-baserade program kan använda WebP-formatet\n direkt.\n .\n Detta gör att GTK-program kan förhandsvisa och läsa in bilder i\n WebP-format.',
  'Compared GDK integration, native WebP support, preview and loading.'),
 'python3-click': (
  'Verktyg för att skapa kommandoradsgränssnitt – Python 3.x',
  ' Click är ett Python-paket för att skapa snygga kommandoradsgränssnitt som\n kan sättas samman med så lite kod som möjligt. Det är ett verktyg för att\n skapa kommandoradsgränssnitt. Det är mycket konfigurerbart och har rimliga\n standardvärden.\n .\n Målet är att göra det snabbt och roligt att skriva kommandoradsverktyg och\n undvika den frustration som uppstår när ett avsett CLI-API inte går att\n implementera.\n .\n Detta är paketet för Python 3.',
  'Compared composability, defaults, CLI API intent and Python version.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-712.json'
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
        validate(row)
        if structure_issues(row['original_long'],long) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-712-') as tmp:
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
