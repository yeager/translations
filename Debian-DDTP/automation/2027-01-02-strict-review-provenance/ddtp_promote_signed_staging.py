#!/usr/bin/env python3
"""Promote fully reviewed, hash-bound signed corrections into the paced queue."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

from ddtp_submit_signed_corrections import signed_previous
from linta_ddtp_batch import LINTER

ROOT = Path(__file__).resolve().parent
TOOLS = ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology')


def current_revision():
    return subprocess.check_output(['git','-C',str(LINTER.parent),'rev-parse','HEAD'],
                                   text=True).strip()


def promote(stage, root, revision):
    serial = stage.name.removeprefix('staged-')
    if not serial.isdigit() or len(serial) != 3 or int(serial) < 571:
        raise ValueError('Not a new staging batch')
    stem = f'DDTP-signed-qa-fixes-{serial}'
    separate_local = int(serial) >= 580
    review_name = (f'offline-review-signed-{serial}.json' if separate_local
                   and (stage / f'offline-review-signed-{serial}.json').exists()
                   else f'malin-independent-signed-{serial}.json')
    names = [stem+'.json', stem+'-alla-granskningar.json', stem+'-l10n-lint.json',
             stem+'-terminologi.jsonl', stem+'-terminologi.sources.json',
             stem+'.sprakcheck.jsonl', review_name,
             f'signed-predecessor-proof-{serial}.json']
    if separate_local:
        from ddtp_verify_offline_signed import author_report_name
        names.append(author_report_name(stage, serial))
    if (root/(stem+'.json')).exists():
        return False
    data = {n:(stage/n).read_bytes() for n in names}
    batch = stage/(stem+'.json')
    rows = json.loads(data[batch.name])
    qa = json.loads(data[stem+'-alla-granskningar.json'])
    proof = json.loads(data[review_name])
    digest = lambda b: hashlib.sha256(b).hexdigest()
    if (len(rows)!=1 or qa.get('linter_revision')!=revision
        or set(qa.get('tools', []))!=set(TOOLS)
        or proof.get('signed_source_verified') is not True
        or proof.get('batch_sha256')!=digest(data[batch.name])
        or proof.get('qa_sha256')!=digest(data[stem+'-alla-granskningar.json'])):
        raise ValueError('Incomplete or stale review evidence')
    signed_previous(rows[0], batch)
    if any((stage/n).read_bytes()!=v for n,v in data.items()):
        raise ValueError('Staging changed during validation')
    for n,v in data.items():
        dest=root/n
        if dest.exists() and dest.read_bytes()!=v:
            raise ValueError('Conflicting destination '+n)
    # Publish sidecars first. The queue only discovers the batch once linked.
    for n in names[1:]+names[:1]:
        dest=root/n
        if dest.exists():
            if dest.read_bytes()!=data[n]: raise ValueError('Concurrent conflict '+n)
            continue
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as tmp:
            tmp.write(data[n]); tmp.flush(); os.fsync(tmp.fileno())
            temp=Path(tmp.name)
        try:
            os.link(temp,dest)
        finally:
            temp.unlink(missing_ok=True)
    return True


def main():
    with (ROOT/'.ddtp-signed-stage-promote.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return
        revision=current_revision()
        count=0
        for stage in sorted((ROOT/'.ddtp-signed-qa').glob('staged-*')):
            serial=stage.name.removeprefix('staged-')
            if not serial.isdigit() or int(serial)<571 or len(serial)!=3: continue
            if (ROOT/f'DDTP-signed-qa-fixes-{serial}.json').exists(): continue
            try:
                if promote(stage,ROOT,revision):
                    count+=1
                    print(stage.name,'promoted',flush=True)
            except (OSError,ValueError,KeyError,StopIteration) as exc:
                print(stage.name,'held:',str(exc)[:160],flush=True)
            if count>=10: break


if __name__=='__main__': main()
