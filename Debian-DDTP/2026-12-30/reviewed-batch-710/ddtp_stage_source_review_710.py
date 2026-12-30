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
 'gir1.2-nautilus-4.1': (
  'Bibliotek för Nautilus-komponenter – GIR-bindningar',
  ' Nautilus är den officiella filhanteraren och det grafiska skalet för\n GNOME-skrivbordet.\n .\n Paketet kan användas av andra paket som använder GIRepository-formatet\n för att generera dynamiska bindningar.',
  'Preserved GIR and GIRepository and checked Nautilus and GNOME roles.'),
 'python3-termcolor': (
  'ANSI-färgformatering för terminalutmatning',
  ' Python-modulen termcolor ger stöd för ANSI-färgformatering av utmatning\n i terminalen. Den kan vara användbar för att visa resultat från enhetstester\n i färg eller för andra slags utdata som behöver färger.',
  'Corrected the ANSI spelling and distinguished output from input.'),
 'python3-zope.configuration': (
  'Zopes markeringsspråk för konfiguration (ZCML)',
  ' Zopes konfigurationssystem är utbyggbart och stöder olika slags\n konfigurationer.\n .\n Det bygger på konfigurationsdirektiv. Användare av systemet anger sina\n konfigurationsval med direktiv skrivna i ett språk. Tanken är att språket ska\n kunna bytas ut. Som standard finns ett XML-baserat språk.\n .\n Detta är Python 3-versionen.',
  'Compared configuration directives, pluggable language and Python version with the source.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-710.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-710-') as tmp:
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
