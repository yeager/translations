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
 'r-cran-fontbitstreamvera': (
  "GNU R-teckensnitt med licensen Bitstream Vera Fonts",
  " Detta GNU R-paket tillhandahåller teckensnitt under licensen\n Bitstream Vera Fonts för paketet r-cran-fontquiver.",
  "Checked the license name and referenced package against the source."),
 'node-d3': (
  'Datadrivna dokument för att visualisera data',
  ' Bibliotek för att visualisera data med hjälp av webbstandarder som SVG,\n Canvas och HTML.\n .\n Kombinerar visualiseringstekniker med ett datadrivet tillvägagångssätt\n för DOM-manipulering.\n .\n Ger användare möjlighet att utnyttja moderna webbläsares funktioner för\n att utforma visuella gränssnitt för data.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.',
  'Compared SVG, Canvas, HTML, DOM manipulation and the browser capabilities.'),
 'libtype-tiny-xs-perl': (
  "Hastighetsökning för vissa inbyggda typvillkor i Type::Tiny",
  ' Type::Tiny är en liten klass för att skapa objekt med typvillkor som i\n Moose och som är kompatibla med Moo, Moose och Mouse.\n .\n Type::Tiny använder vid behov Type::Tiny::XS för snabbare C-baserade\n implementationer av vissa typvillkor.',
  'Checked Type::Tiny, optional XS implementations and framework names.'),
 'node-d3-fetch': (
  'Enkel parsning för Fetch',
  ' Den här modulen förenklar parsning med Fetch som grund. Modulen\n ersatte d3-request.\n .\n Fetch-standarden definierar begäranden, svar och processen som binder\n samman dem, hämtning.\n .\n Modulen har inbyggt stöd för parsning av JSON, CSV och TSV. Ytterligare\n format kan parsas med hjälp av text direkt.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.',
  'Compared the Fetch process, supported formats and Node.js description.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-709.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-709-') as tmp:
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
