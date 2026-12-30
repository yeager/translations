#!/usr/bin/env python3
"""Stage two wording corrections after the separate local comparison."""
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage

root=Path(__file__).resolve().parent
old_path=root/'DDTP-archive-yeager-reviewed-762.json'
names={'libecore-con1t64','python3-gdbm'}
old={r['package']:r for r in json.loads(old_path.read_text()) if r['package'] in names}
assert set(old)==names
new=[]
for name,r in old.items():
    text=r['candidate_long']
    if name=='libecore-con1t64':
        assert text.count('tillförlitliga uttag')==1
        text=text.replace('tillförlitliga uttag','tillförlitliga socketar')
        note='Compared the source again; reliable sockets denotes reliable socket endpoints. The package name is unchanged.'
    else:
        assert text.count('delar ut gdbm-modulen')==1
        text=text.replace('delar ut gdbm-modulen','bryter ut gdbm-modulen').replace('beroendeavtrycket','antalet beroenden')
        note='Compared the source again; Debian splits the module out of the standard library to reduce dependencies.'
    row=dict(r,candidate_long=text,review_note=note)
    validate(row)
    assert sha(row['original_short'],row['original_long'])==row['source_sha256']
    assert not structure_issues(row['original_long'],text) and not issues(row) and not triage(row)['issues']
    new.append(row)

with (root/'.ddtp-stage-curated.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX)
    journal=[json.loads(l) for l in (root/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
    assert not any(r['package'] in names for r in journal), 'Previous write requires reconciliation'
    with tempfile.TemporaryDirectory(prefix='ddtp-malin-corrections-') as tmp:
        for i in range(764,100000):
            batch=root/f'DDTP-archive-yeager-reviewed-{i:03d}.json'
            try:
                with batch.open('x') as reserved:reserved.write('[]\n')
                break
            except FileExistsError:continue
        stage=Path(tmp)/batch.name
        write_json(stage,new)
        subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=root)
        qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
        assert qa['all_five_reports_current']==len(new) and not qa['lint_errors']
        with (root/'.ddtp-independent-evidence.lock').open('a') as evidence_lock:
            fcntl.flock(evidence_lock,fcntl.LOCK_EX)
            ep=root/'DDTP-separate-language-reviews.json'
            evidence=json.loads(ep.read_text())
            manifest=root/'DDTP-archive-replacements.json'
            replacements=json.loads(manifest.read_text())
            evidence=[e for e in evidence if e['package'] not in names]
            for row in new:
                name=row['package']; previous=old[name]
                replacements[name]=dict(old_batch=old_path.name,old_source_sha256=previous['source_sha256'],
                    old_candidate_sha256=candidate_sha(previous),source_sha256=row['source_sha256'],
                    new_candidate_sha256=candidate_sha(row),note=row['review_note'])
                evidence.append(dict(package=name,source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),batch=batch.name,
                    review_method='local_assistant_source_comparison',review_note=row['review_note'],
                    compared_at=time.time()))
            write_json(manifest,replacements)
            write_json(ep,evidence)
        for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
            fd,temp=tempfile.mkstemp(dir=root,prefix='.'+path.name+'.')
            os.close(fd);shutil.copyfile(path,temp);os.replace(temp,root/path.name)
print('Staged corrected revisions',batch.name)
