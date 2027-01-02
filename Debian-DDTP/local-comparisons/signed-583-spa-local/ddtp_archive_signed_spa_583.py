#!/usr/bin/env python3
"""Archive reviewed SPA correction and its preserved earlier local revisions."""
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive
from ddtp_send_parallel import validate
from ddtp_submit_signed_corrections import signed_previous

REL = Path('Debian-DDTP/local-comparisons/signed-583-spa-local')
ORIGINAL_BATCH_SHA = 'aa967463258fb5873bbaa396cd0b67259ae16a01dc4b7beaf1330740d2574bef'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    stage = ROOT / '.ddtp-signed-qa/staged-583'
    variants = ROOT / '.ddtp-signed-qa/alternatives'
    batch = stage / 'DDTP-signed-qa-fixes-583.json'
    qa = stage / 'DDTP-signed-qa-fixes-583-alla-granskningar.json'
    row, = json.loads(batch.read_text())
    validate(row)
    signed_previous(row, batch)
    if (ROOT / batch.name).read_bytes() != batch.read_bytes():
        raise ValueError('Activated SPA batch differs')
    old = variants / '583-v1/DDTP-signed-qa-fixes-583.json'
    newer = variants / '583-v3/DDTP-signed-qa-fixes-583.json'
    if sha(old) != ORIGINAL_BATCH_SHA or newer.read_bytes() != batch.read_bytes():
        raise ValueError('Preserved SPA revisions differ')
    preflight = ROOT / 'DDTP-signed-preflight-583-v3.json'
    check = json.loads(preflight.read_text())
    if (check['source_sha256'] != row['source_sha256']
        or check['batch_sha256'] != sha(batch) or check['qa_sha256'] != sha(qa)
        or check['description_id'] != 298600
        or check['public_swedish_matches_signed_predecessor'] is not True
        or check['new_candidate_public_at_check'] is not False):
        raise ValueError('SPA read-only preflight differs')
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sync_archive()
        if git('cat-file', '-e', 'HEAD:' + REL.as_posix(), check=False).returncode == 0:
            print('Already archived', REL, flush=True)
            return
        with tempfile.TemporaryDirectory(prefix='ddtp-spa-583-') as tmp:
            out = Path(tmp) / 'snapshot'
            out.mkdir()
            shutil.copytree(stage, out / 'active-local-stage')
            for name in ('583-v1', '583-v2', '583-v3'):
                shutil.copytree(variants / name, out / name)
            shutil.copy2(preflight, out / preflight.name)
            shutil.copy2(ROOT / Path(__file__).name, out / Path(__file__).name)
            (out / 'README.md').write_text(
                '# SPA correction, local evidence\n\n'
                'The original literal proper-name revision (v1), a provisional '
                'unwrapped alternative (v2), and the independently reviewed and '
                'format-checked Swedish SPA expansion (v3) are preserved. '
                'PipeWire documents SPA as Simple Plugin API at '
                'https://docs.pipewire.org/page_spa.html. Public DDTP was read '
                'to confirm the exact old Swedish predecessor before local '
                'activation. This evidence does not establish DDTSS account '
                'approval or signed publication.\n')
            (out / 'SHA256SUMS').write_text(''.join(
                hashlib.sha256(path.read_bytes()).hexdigest() + '  ' +
                path.relative_to(out).as_posix() + '\n'
                for path in sorted(out.rglob('*')) if path.is_file() and path.name != 'SHA256SUMS'))
            run('gitleaks', 'dir', out, '--no-banner', '--redact')
            dest = REPO / REL
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, dest)
        git('add', '--sparse', REL.as_posix())
        git('commit', '-m', 'Archive DDTP local comparisons signed 583 SPA')
        push()
        print('Archived', REL, git('rev-parse', 'HEAD').stdout.strip(), flush=True)


if __name__ == '__main__':
    main()
