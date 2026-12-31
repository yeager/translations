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
TEXT = {'lmms': ('Linux Multimedia Studio', ' LMMS syftar till att vara ett fritt alternativ till populära men\n kommersiella program med sluten källkod, som FruityLoops, Cubase och\n Logic. Med det kan du skapa musik på datorn genom att skapa loopar,\n syntetisera och mixa ljud, arrangera samplingar och spela med ditt\n MIDI-klaviatur med mera.\n .\n LMMS kombinerar funktionerna i ett tracker- eller sequencerprogram för\n hantering av mönster, kanaler, samplingar, låtar och effekter med kraftfulla\n syntar och samplare i ett modernt och lättanvänt grafiskt gränssnitt.', 'Compared audio samples, sequencing and the graphical interface.'), 'python3-dockerpty': ('Hantering av pseudo-tty för Docker-klienten i Python (Python 3.x)', ' Tillhandahåller den funktionalitet som behövs för att hantera den\n pseudoterminal (PTY) som tilldelats en Docker-container via\n Python-klienten.\n .\n Detta paket tillhandahåller Python 3.x-versionen av dockerpty.', 'Compared PTY allocation and the Python client.'), 'python3-msal': ('Microsoft Authentication Library (MSAL) för Python', ' Microsoft Authentication Library för Python gör det möjligt för program\n att integreras med Microsofts identitetsplattform. Det låter dig logga in\n användare eller appar med Microsoft-identiteter, såsom Azure AD,\n Microsoft Accounts och Azure AD B2C-konton, och hämta token för att anropa\n Microsofts API:er som Microsoft Graph eller dina egna API:er som\n registrerats på identitetsplattformen. Det bygger på branschstandarderna\n OAuth2 och OpenID Connect.', 'Compared identity types, tokens, APIs and protocol names.'), 'python3-netcdf4': ('Python 3-gränssnitt till biblioteket netCDF4', ' NetCDF version 4 har många funktioner som saknas i tidigare versioner av\n biblioteket och bygger på HDF5. Modulen kan läsa och skriva filer i både\n det nya netCDF 4-formatet och det äldre netCDF 3-formatet samt skapa\n filer som HDF5-klienter kan läsa. Gränssnittet är utformat efter\n Scientific.IO.NetCDF och bör vara välbekant för användare av den modulen.\n .\n De flesta nya funktionerna i netCDF 4 stöds, såsom flera obegränsade\n dimensioner, grupper och datakomprimering med zlib. Alla nya numeriska\n datatyper, till exempel 64-bitars och osignerade heltal, stöds.\n Sammansatta datatyper och datatyper med variabel längd (vlen) stöds,\n men inte enum- och opaque-typer. Blandningar av sammansatta typer och\n vlen-typer stöds inte, vare sig sammansatta typer som innehåller vlen\n eller vlen-typer som innehåller sammansatta typer.\n .\n Detta paket innehåller netCDF 4-modulen för Python 3.', 'Compared supported and unsupported data types and preserved format names.'), 'phonon-backend-vlc-common': ('Phonons VLC-bakändar – gemensamma filer', ' Phonon är KF5:s multimedia-API och tillhandahåller ett uppgiftsorienterat\n abstraktionslager för att fånga, mixa, bearbeta och spela upp ljud- och\n videoinnehåll.\n .\n Detta paket innehåller de gemensamma filerna för ikonerna som används av\n Phonons VLC-bakändar.', 'Distinguished backends from APIs and preserved Phonon/KF5.'), 'r-cran-thematic': ('Enhetlig och automatisk tematisering för GNU R', ' Detta paket ger enhetlig och automatisk tematisering av grafiken i\n ggplot2, lattice och base i R utifrån några val, däribland förgrundsfärg,\n bakgrundsfärg, accentfärg och typsnittsfamilj. Typsnitt som saknas på\n systemet men kan hämtas från Google Fonts kan automatiskt hämtas,\n cachelagras och registreras för användning med paketen showtext och ragg.', 'Compared R graphics themes, font retrieval and registration.'), 'r-cran-spacetime': ('Klasser och metoder för spatiotemporala data', ' Klasser och metoder för spatiotemporala data, inklusive regelbundna\n rumstidsfält, glesa fält, oregelbundna data och banor. Här finns även\n hjälpfunktioner för att rita data som kartsekvenser, i rutnät eller\n animationer, eller som flera tidsserier. Metoderna omfattar rumsligt och\n tidsmässigt urval och delmängder samt rumslig, tidsmässig och\n spatiotemporal matchning eller aggregering, hämtning av koordinater,\n utskrift och sammanfattning.', 'Compared spatial and temporal selection, matching and subsetting.'), 'firefox-esr-l10n-hr': ('Kroatiskt språkpaket för Firefox ESR', ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbapplikationsteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till kroatiska.', 'Compared browser features and locale.')}


def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-739.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-739-') as tmp:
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
