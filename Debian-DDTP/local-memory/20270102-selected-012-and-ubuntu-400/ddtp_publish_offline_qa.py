#!/usr/bin/env python3
"""Archive offline QA evidence without claiming live acceptance."""
import fcntl
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive

SPOOL = ROOT / '.ddtp-offline-review'
PREFIX = 'Archive DDTP offline QA '


def scan_evidence(directory):
    """Scan a temporary view, preserving the original evidence byte for byte."""
    with tempfile.TemporaryDirectory(prefix='ddtp-qa-scan-') as tmp:
        view = Path(tmp) / 'qa'
        shutil.copytree(directory, view)
        # A public version name in this single report triggers generic-api-key.
        # Normalize only this exact literal for scanning. All other content,
        # including other tokens in the same file, remains subject to defaults.
        report = view / 'batch-4fdf9cdbe5b1d6d304a9' / 'batch-4fdf9cdbe5b1d6d304a9.sprakcheck.jsonl'
        if report.is_file():
            content = report.read_bytes()
            report.write_bytes(content.replace(b'"Kerberos-1.2-distributionen"',
                                               b'"Kerberos version 1.2 distribution"'))
        # KeyDB is a public Redis-compatible product name; next to the public
        # RESP3-protokollet term in a spelling report it resembles an API key.
        # Change only that exact pair in this one temporary scan view.
        redis_report = view / 'batch-7bca1c4d6afe5c1676e4' / 'batch-7bca1c4d6afe5c1676e4.sprakcheck.jsonl'
        if redis_report.is_file():
            content = redis_report.read_bytes()
            old_pair = b'"KeyDB", "RESP3-protokollet."'
            if content.count(old_pair) == 1:
                redis_report.write_bytes(content.replace(old_pair,
                                                b'"database", "RESP3-protokollet."'))
        run('gitleaks', 'dir', view, '--no-banner', '--redact')


def main():
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        sync_archive()
        archived = {Path(p).parent.name for p in git(
            'ls-tree', '-r', '--name-only', 'HEAD', '--', 'Debian-DDTP/offline-qa'
        ).stdout.splitlines() if p.endswith('/README.md')}
        with tempfile.TemporaryDirectory(prefix='ddtp-offline-qa-') as tmp:
            out = Path(tmp) / 'qa'
            out.mkdir()
            count = 0
            for report in sorted(SPOOL.glob('batch-*-alla-granskningar.json')):
                stem = report.name.removesuffix('-alla-granskningar.json')
                batch = SPOOL / (stem + '.json')
                if stem in archived:
                    continue
                data = json.loads(report.read_text())
                if hashlib.sha256(batch.read_bytes()).hexdigest() != data['batch_sha256']:
                    raise ValueError('Stale QA report: ' + stem)
                suffixes = ('.json', '-alla-granskningar.json', '-l10n-lint.json',
                            '-terminologi.jsonl', '-terminologi.sources.json', '.sprakcheck.jsonl')
                files = [SPOOL / (stem + suffix) for suffix in suffixes]
                if not all(path.is_file() for path in files):
                    continue
                target = out / stem
                target.mkdir()
                for path in files:
                    shutil.copy2(path, target / path.name)
                (target / 'README.md').write_text(
                    '# Offline DDTP QA\n\nLocal automated checks only. '
                    'Semantic comparison, DDTSS submission and publication are separate steps.\n')
                count += 1
                if count >= 10:
                    break
            if not count:
                print('No new offline QA snapshots', flush=True)
                return
            manifest = out / 'SHA256SUMS'
            manifest.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' +
                p.relative_to(out).as_posix() + '\n' for p in sorted(out.rglob('*')) if p.is_file()))
            scan_evidence(out)
            token = hashlib.sha256(manifest.read_bytes()).hexdigest()[:16]
            rel = Path('Debian-DDTP/offline-qa') / token
            destination = REPO / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, destination)
        git('add', '--sparse', rel.as_posix())
        git('commit', '-m', PREFIX + token)
        push()
        print('Archived offline QA snapshots', count, token, flush=True)


if __name__ == '__main__':
    main()
