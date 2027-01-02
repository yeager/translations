#!/usr/bin/env python3
"""Archive exact, independently reviewed local signed drafts 591 through 593."""
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive
from ddtp_send_parallel import validate
from ddtp_submit_signed_corrections import signed_previous

SERIALS = (591, 592, 593)
REL = Path('Debian-DDTP/local-comparisons/signed-591-593-local')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files_for(serial):
    stage = ROOT / '.ddtp-signed-qa' / f'staged-{serial}'
    stem = f'DDTP-signed-qa-fixes-{serial}'
    names = (f'{stem}.json', f'{stem}-alla-granskningar.json',
             f'{stem}-l10n-lint.json', f'{stem}-terminologi.jsonl',
             f'{stem}-terminologi.sources.json', f'{stem}.sprakcheck.jsonl',
             f'author-semantic-signed-{serial}.json',
             f'malin-independent-signed-{serial}.json',
             f'signed-predecessor-proof-{serial}.json')
    files = [stage / name for name in names]
    if not all(path.is_file() for path in files):
        raise ValueError(f'Incomplete local evidence: {serial}')
    batch = files[0]
    row, = json.loads(batch.read_text())
    validate(row)
    signed_previous(row, batch)
    if (ROOT / batch.name).read_bytes() != batch.read_bytes():
        raise ValueError(f'Activated batch differs: {serial}')
    return files


def main():
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sync_archive()
        if git('cat-file', '-e', 'HEAD:' + REL.as_posix(), check=False).returncode == 0:
            print('Already archived', REL, flush=True)
            return
        evidence = {n: files_for(n) for n in SERIALS}
        preflight = ROOT / 'DDTP-signed-preflight-591-593.json'
        if not preflight.is_file():
            raise ValueError('Read-only preflight evidence missing')
        pre = json.loads(preflight.read_text())
        if [r['serial'] for r in pre['rows']] != list(SERIALS):
            raise ValueError('Preflight serials differ')
        for item in pre['rows']:
            serial = item['serial']
            batch, qa = evidence[serial][:2]
            if item['batch_sha256'] != digest(batch) or item['qa_sha256'] != digest(qa):
                raise ValueError(f'Preflight hashes differ: {serial}')
        with tempfile.TemporaryDirectory(prefix='ddtp-signed-local-') as tmp:
            out = Path(tmp) / 'snapshot'
            out.mkdir()
            shutil.copy2(preflight, out / preflight.name)
            shutil.copy2(ROOT / Path(__file__).name, out / Path(__file__).name)
            for serial, paths in evidence.items():
                sub = out / f'staged-{serial}'
                sub.mkdir()
                for path in paths:
                    shutil.copy2(path, sub / path.name)
            (out / 'README.md').write_text(
                '# Local signed DDTP corrections 591–593\n\n'
                'Exact signed English and Swedish predecessor, read-only public DDTP '
                'preflight, five-tool QA, author comparison and independent Malin '
                'comparison were verified. These files document local staging only. '
                'DDTSS submission, account review and signed publication require '
                'separate receipts.\n')
            (out / 'SHA256SUMS').write_text(''.join(
                hashlib.sha256(path.read_bytes()).hexdigest() + '  ' +
                path.relative_to(out).as_posix() + '\n'
                for path in sorted(out.rglob('*')) if path.is_file() and path.name != 'SHA256SUMS'))
            run('gitleaks', 'dir', out, '--no-banner', '--redact')
            destination = REPO / REL
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, destination)
        git('add', '--sparse', REL.as_posix())
        git('commit', '-m', 'Archive DDTP local comparisons signed 591 593')
        push()
        print('Archived', REL, git('rev-parse', 'HEAD').stdout.strip(), flush=True)


if __name__ == '__main__':
    main()
