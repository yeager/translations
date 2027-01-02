#!/usr/bin/env python3
"""Archive exact, independently compared local Ubuntu reuse revision 002/020–039."""
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive
from ddtp_send_parallel import validate

STEM = 'DDTP-ubuntu-reuse-local-audit-002-corrected-020-039'
REL = Path('Debian-DDTP/local-comparisons/ubuntu-reuse-002-020-039-local')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def candidate_sha(row):
    return hashlib.sha256((row['candidate_short'] + '\n' + row['candidate_long']).encode()).hexdigest()

def evidence():
    names = [
        'DDTP-ubuntu-reuse-local-audit-002.json',
        'DDTP-ubuntu-reuse-local-audit-002-alla-granskningar.json',
        'DDTP-ubuntu-reuse-local-audit-002-author-triage-020-039.json',
        STEM + '.json', STEM + '-manifest.json', STEM + '-alla-granskningar.json',
        STEM + '-l10n-lint.json', STEM + '-terminologi.jsonl',
        STEM + '-terminologi.sources.json', STEM + '.sprakcheck.jsonl',
        STEM + '-author.json',
        'malin-independent-ubuntu-reuse-002-corrected-020-039.json',
        Path(__file__).name,
    ]
    files = [ROOT / n for n in names]
    if not all(p.is_file() for p in files):
        raise ValueError('Incomplete local evidence')
    original, original_qa, triage, batch, manifest, qa = files[:6]
    author, independent = files[-3:-1]
    orig_rows = json.loads(original.read_text())
    rows = json.loads(batch.read_text())
    m = json.loads(manifest.read_text())
    q = json.loads(qa.read_text())
    if len(rows) != len(m['rows']) or len(rows) != 11:
        raise ValueError('Revision row count differs')
    if m['source_batch_sha256'] != sha(original) or m['revised_batch_sha256'] != sha(batch):
        raise ValueError('Manifest batch hash differs')
    if q['batch_sha256'] != sha(batch) or q['total'] != len(rows) or q['all_five_reports_current'] != len(rows) or q['lint_errors'] or q['lint_warnings']:
        raise ValueError('Five-tool QA is incomplete or flagged')
    t = json.loads(triage.read_text())
    if t['batch_sha256'] != sha(original) or t['qa_sha256'] != sha(original_qa):
        raise ValueError('Original triage hash differs')
    by_original = {(r['package'], r['source_sha256']): r for r in orig_rows}
    for row, item, qr in zip(rows, m['rows'], q['rows']):
        validate(row)
        key = row['package'], row['source_sha256']
        old = by_original[key]
        if any((item['package'] != row['package'], item['source_sha256'] != row['source_sha256'],
                item['original_candidate_sha256'] != candidate_sha(old),
                item['revised_candidate_sha256'] != candidate_sha(row),
                qr['package'] != row['package'], qr['source_sha256'] != row['source_sha256'],
                qr['candidate_sha256'] != candidate_sha(row), not qr['all_five_reports_current'])):
            raise ValueError('Row hash or five-tool QA differs: ' + row['package'])
    for p in (author, independent):
        proof = json.loads(p.read_text())
        if proof['batch_sha256'] != sha(batch) or proof['qa_sha256'] != sha(qa) or not proof['signed_source_verified'] or len(proof['rows']) != len(rows):
            raise ValueError('Separate comparison proof differs: ' + p.name)
        for row, proof_row in zip(rows, proof['rows']):
            if proof_row['package'] != row['package'] or proof_row['source_sha256'] != row['source_sha256'] or proof_row['candidate_sha256'] != candidate_sha(row):
                raise ValueError('Comparison row differs: ' + row['package'])
            if p == independent and proof_row.get('verdict') != 'equivalent':
                raise ValueError('Independent comparison not equivalent: ' + row['package'])
            if p == author and proof_row.get('finding') != 'semantically_equivalent':
                raise ValueError('Author comparison not equivalent: ' + row['package'])
    return files

def main():
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sync_archive()
        if git('cat-file', '-e', 'HEAD:' + REL.as_posix(), check=False).returncode == 0:
            print('Already archived', REL, flush=True)
            return
        files = evidence()
        with tempfile.TemporaryDirectory(prefix='ddtp-ubuntu-reuse-002-020-039-') as tmp:
            out = Path(tmp) / 'snapshot'
            out.mkdir()
            for p in files:
                shutil.copy2(p, out / p.name)
            (out / 'README.md').write_text(
                '# Local Ubuntu reuse correction, checkpoint 020–039\n\n'
                'Eleven revised Swedish descriptions were compared with exact signed English. '
                'Original Ubuntu text, hash-bound manifest, five-tool QA, author comparison and '
                'separate Malin comparison are included. This is local evidence only. '
                'DDTSS submission, account approvals and public publication are not established.\n')
            (out / 'SHA256SUMS').write_text(''.join(
                sha(p) + '  ' + p.name + '\n' for p in sorted(out.iterdir()) if p.is_file() and p.name != 'SHA256SUMS'))
            run('gitleaks', 'dir', out, '--no-banner', '--redact')
            destination = REPO / REL
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, destination)
        git('add', '--sparse', REL.as_posix())
        git('commit', '-m', 'Archive DDTP local comparisons Ubuntu reuse 002 020 039')
        push()
        remote = git('ls-remote', 'origin', 'refs/heads/main').stdout.split()[0]
        head = git('rev-parse', 'HEAD').stdout.strip()
        if remote != head:
            raise RuntimeError('Remote verification differs')
        print('Archived', REL, head, flush=True)

if __name__ == '__main__':
    main()
