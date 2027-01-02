#!/usr/bin/env python3
"""Archive completed legacy review evidence in the shared translations repo."""
import fcntl
import hashlib
import json
import re
import tempfile
import shutil
import sqlite3
from pathlib import Path

from ddtp_publish_reviewed_batches import REPO, ROOT, git, push, run, sync_archive
from ddtp_legacy_review_batch import digest


def main():
    log=ROOT/'DDTP-legacy-autobind-receipts.jsonl'
    if not log.exists(): return
    with (REPO/'.ddtp-archive-publisher.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return
        sync_archive()
        for line in log.read_text().splitlines():
            try: receipt=json.loads(line)
            except ValueError: continue
            name=receipt.get('batch','')
            match=re.fullmatch(r'DDTP-legacy-independent-(\d{3})\.json',name)
            if not match or int(match[1]) <= 6 or not receipt.get('bound'): continue
            batch=ROOT/name
            qa=batch.with_name(batch.stem+'-alla-granskningar.json')
            manifest=batch.with_suffix('.manifest.json')
            candidates=[ROOT/f'malin-independent-legacy-{match[1]}.json',
                        ROOT/f'model-local-legacy-{match[1]}.json']
            review=next((p for p in candidates if p.is_file() and
                         [digest(x) for x in (batch,qa,manifest,p)] == receipt.get('identity')),
                        candidates[0])
            paths=[batch,qa,manifest,review]
            paths.extend(p for p in (batch.with_name(batch.stem+suffix) for suffix in
                ('.sprakcheck.jsonl','-terminologi.jsonl','-terminologi.sources.json',
                 '-l10n-lint.json')) if p.is_file())
            if not all(p.is_file() for p in paths): continue
            identity=[digest(p) for p in (batch,qa,manifest,review)]
            if identity != receipt.get('identity'): continue
            report=json.loads(review.read_text())
            if report.get('batch') != name or report.get('batch_sha256') != identity[0]: continue
            rel=Path('Debian-DDTP/local-comparisons')/f'legacy-independent-{match[1]}-autobind'
            out=REPO/rel
            if out.exists(): continue
            with tempfile.TemporaryDirectory(prefix='ddtp-legacy-archive-') as tmp:
                out=Path(tmp)/'batch'
                out.mkdir(parents=True)
                for path in paths: shutil.copy2(path,out/path.name)
                db=sqlite3.connect('file:'+str(ROOT/'.ddtp-offline-review/queue.sqlite3')+'?mode=ro',uri=True)
                evidence=[]
                try:
                    for row in json.loads(manifest.read_text())['rows']:
                        current=db.execute('SELECT status,evidence FROM jobs WHERE package=? AND source=? AND candidate=?',
                            tuple(row[k] for k in ('package','source_sha256','candidate_sha256'))).fetchone()
                        if not current: continue
                        status,raw=current
                        entry=json.loads(raw or '{}')
                        separate=entry.get('separate_local_comparison') or {}
                        if separate.get('report_sha256') != identity[3]: continue
                        evidence.append(dict(row,status=status,manual_note=entry.get('manual_note'),
                            compared_at=entry.get('compared_at'),separate_local_comparison=separate,
                            local_qa_hold=entry.get('local_qa_hold'),
                            signed_source_revalidation=entry.get('signed_source_revalidation')))
                finally: db.close()
                (out/'bound-evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
                (out/'autobind-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
                (out/'README.md').write_text('# Legacy independent review\n\n'
                    + ('A local model performed this pass; it is not a Malin person or account vote. '
                       if report.get('reviewer_kind') == 'local_model' else '')
                    + 'Local review evidence only. '
                    'Queue status is a snapshot and does not establish DDTSS approval or publication.\n')
                (out/'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'
                    for p in sorted(out.iterdir()) if p.is_file()))
                run('gitleaks','dir',out,'--no-banner','--redact')
                destination=REPO/rel
                destination.parent.mkdir(parents=True,exist_ok=True)
                shutil.copytree(out,destination)
            git('add','--sparse',rel.as_posix())
            git('commit','-m','Archive DDTP local comparisons legacy autobind '+match[1])
            push()
            print('Archived',rel,flush=True)
            break


if __name__ == '__main__': main()
