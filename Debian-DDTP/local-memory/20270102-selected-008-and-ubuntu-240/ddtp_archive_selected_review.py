#!/usr/bin/env python3
"""Archive complete local DDTP selected-review evidence, never account attestations."""
import fcntl
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

import ddtp_publish_reviewed_batches as publisher
from ddtp_agent_review_evidence import verified_finding
from ddtp_queue_correct_worker import candidate_sha
from ddtp_bind_offline_direct_selected import TOOLS

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence(root, number):
    if not 1 <= number <= 999:
        raise ValueError('Invalid packet number')
    batch = root / f'DDTP-offline-assistant-current-selected-{number:03}.json'
    proof = root / f'malin-independent-offline-assistant-current-selected-{number:03}.json'
    report = json.loads(proof.read_text())
    if (report['batch'] != batch.name or report['batch_sha256'] != digest(batch)
            or report.get('signed_source_verified') is not True):
        raise ValueError('Unbound source evidence')
    qa_name = report['qa_report']
    if Path(qa_name).name != qa_name:
        raise ValueError('Invalid QA path')
    qa = root / qa_name
    checks = json.loads(qa.read_text())
    rows = json.loads(batch.read_text())
    if (digest(qa) != report['qa_sha256'] or checks['batch_sha256'] != digest(batch)
            or set(checks['tools']) != TOOLS
            or checks['all_five_reports_current'] != len(rows)
            or len(report['rows']) != len(rows) or not rows):
        raise ValueError('Incomplete QA or review')
    for row in rows:
        if not verified_finding(proof.name, digest(proof), row, row['source_sha256'],
                                candidate_sha(row), root):
            raise ValueError('Unbound review finding')
    files = {batch, proof, qa}
    for suffix in ('-l10n-lint.json', '-terminologi.jsonl',
                   '-terminologi.sources.json', '.sprakcheck.jsonl'):
        path = batch.with_name(batch.stem + suffix)
        if not path.is_file():
            raise ValueError('Missing QA sidecar: ' + path.name)
        files.add(path)
    return sorted(files)


def main():
    repo = publisher.REPO
    with (repo / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        publisher.sync_archive()
        proofs = sorted(ROOT.glob('malin-independent-offline-assistant-current-selected-*.json'))
        for proof in proofs:
            match = re.fullmatch(r'malin-independent-offline-assistant-current-selected-(\d{3})\.json',
                                 proof.name)
            if not match:
                continue
            number = int(match.group(1))
            rel = Path('Debian-DDTP/local-memory/selected-review') / f'{number:03}'
            if publisher.git('cat-file', '-e', 'HEAD:' + rel.as_posix(), check=False).returncode == 0:
                continue
            try:
                files = evidence(ROOT, number)
            except (OSError, ValueError, KeyError, TypeError):
                continue
            dest = repo / rel
            if dest.exists():
                raise RuntimeError('Uncommitted archive directory: ' + str(rel))
            dest.mkdir(parents=True)
            for path in files:
                shutil.copy2(path, dest / path.name)
            (dest / 'README.md').write_text(
                '# Local selected review\n\nSource-bound local findings and five-tool QA. '
                'Findings may include rejected revisions. This is not a DDTSS account receipt '
                'or proof of publication.\n')
            sums = ''.join(digest(f) + '  ' + f.name + '\n' for f in sorted(dest.iterdir()))
            (dest / 'SHA256SUMS').write_text(sums)
            publisher.git('add', '--sparse', rel.as_posix())
            publisher.git('commit', '-m', 'Archive DDTP local memory evidence selected review ' + f'{number:03}')
            publisher.push()


if __name__ == '__main__':
    main()
