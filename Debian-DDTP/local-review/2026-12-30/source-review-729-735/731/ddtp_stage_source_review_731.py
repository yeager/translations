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
TEXT = {'libdlt3': ('Bibliotek för diagnostisk loggning och spårning (DLT)', ' Komponenten tillhandahåller ett gränssnitt för loggning och spårning\n baserat på det standardiserade protokollet i AUTOSAR-standarden 4.0 DLT.\n COVESA-komponenter och andra program kan använda programvaran för\n loggning.\n .\n DLT-biblioteket används av program som behöver logga direkt till en\n DLT-demon och av program som vill läsa loggar från DLT-demonen.', 'Distinguished logging from login and preserved AUTOSAR version.'), 'libcgi-emulate-psgi-perl': ('PSGI-adapter för CGI', ' CGI::Emulate::PSGI låter ett program som utvecklats för CGI-miljön köras\n i en PSGI-miljö och därmed på alla de bakomliggande system som PSGI stöder.\n .\n Det fungerar genom att översätta miljön som PSGI-specifikationen\n tillhandahåller till den miljö som CGI-specifikationen förväntar sig.\n På samma sätt fångar det upp utdata i det format som CGI-standarden\n anger och översätter dem till det format som PSGI-standarden förväntar\n sig med hjälp av modulen CGI::Parse::PSGI.', 'Preserved module names and both interface specifications.'), 'python3-json5': ('Hantera data i JSON5-format i Python', ' En implementation för läsning och skrivning av JSON5-data som följer\n Pythons vanliga JSON-programmeringsgränssnitt för att vara enkel att\n använda.\n .\n Detta paket installerar biblioteket för Python 3.', 'Translated reader/writer as reading and writing data.')}


def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-731.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-731-') as tmp:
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
