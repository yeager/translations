#!/usr/bin/env python3
"""Archive exact public readbacks after ordered account reviews."""
from ddtp_publish_reviewed_batches import sync_archive
import fcntl
import hashlib
import json
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_publish_reviewed_batches import git, run, REPO, ROOT

PREFIX = 'Archive DDTP public readbacks'

def lines(path):
    if not path.exists():
        return
    with path.open() as stream:
        for line in stream:
            try:
                yield json.loads(line)
            except ValueError:
                break  # An append may still be in progress.

def identity(row):
    return tuple(row.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))

def normalize_signed_readback(row):
    """Translate only complete exact-public receipts into the archive format."""
    if (row.get('status') != 'exact_public' or not row.get('release_sha256')
        or not row.get('description_id') or not row.get('url')
        or not all(identity(row)) or not isinstance(row.get('checked_at'), (int, float))):
        return None
    try:
        stamp = datetime.fromtimestamp(row['checked_at'], timezone.utc).isoformat()
    except (ValueError, OverflowError, OSError):
        return None
    return dict(row, status='verified', submitted=True, difference_kind='match',
                timestamp_utc=stamp)

def main():
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('Archive publisher busy', flush=True)
            return
        sync_archive()
        base = Path('Debian-DDTP/public-readbacks')
        index_path = REPO / base / 'index.json'
        seen = set(json.loads(index_path.read_text()) if index_path.exists() else [])
        audit = json.loads((ROOT / 'DDTP-assistant-chain-audit.json').read_text())
        verified = {tuple(k) for k in audit['verified_keys'] if len(k) == 3}
        # Match the same public evidence sources used by the chain audit.
        # Older verifiers recorded an exact match as status=verified without
        # a separate difference_kind field.
        public = {}
        def stamp(receipt):
            try:
                return datetime.fromisoformat(receipt['timestamp_utc']).timestamp()
            except (KeyError, ValueError, TypeError):
                return 0
        paths = [*ROOT.glob('DDTP-*-public-check.jsonl'),
                 ROOT / 'DDTP-archive-publication-checks.jsonl']
        for path in paths:
            for receipt in lines(path):
                if (receipt.get('status') != 'verified' or receipt.get('submitted') is not True
                    or receipt.get('difference_kind') not in (None, 'match') or not stamp(receipt)):
                    continue
                key = identity(receipt)
                if stamp(receipt) > stamp(public.get(key, {})):
                    public[key] = receipt
        for raw in lines(ROOT / 'DDTP-postpublication-readbacks-001.jsonl'):
            receipt = normalize_signed_readback(raw)
            if not receipt:
                continue
            key = identity(receipt)
            if stamp(receipt) > stamp(public.get(key, {})):
                public[key] = receipt
        records, rows = current_submitted_index(ROOT)
        chosen = []
        for key in sorted(verified):
            token = hashlib.sha256(json.dumps(key, ensure_ascii=False).encode()).hexdigest()
            if token in seen or key not in public:
                continue
            name, source, candidate = key
            row, receipt = rows.get(name), public[key]
            if not row or row.get('source_sha256') != source or candidate_sha(row) != candidate:
                continue
            if sha(row['original_short'], row['original_long']) != source:
                continue
            if records.get(name, {}).get('description_id') != receipt.get('description_id'):
                continue
            if requires_scope_review(row['original_short'], row['original_long']) or RISK.search(
                    row['original_short'] + ' ' + row['original_long']):
                continue
            chosen.append(dict(
                identity_sha256=token,
                translation={k: row[k] for k in ('package', 'original_short', 'original_long',
                             'candidate_short', 'candidate_long', 'source_sha256')},
                candidate_sha256=candidate,
                public_readback={k: receipt.get(k) for k in ('description_id', 'timestamp_utc',
                                 'status', 'difference_kind', 'url', 'release_sha256')},
            ))
            if len(chosen) == 100:
                break
        if not chosen:
            print('No new exact public readbacks', flush=True)
            return
        token = hashlib.sha256(json.dumps([r['identity_sha256'] for r in chosen]).encode()).hexdigest()[:16]
        rel = base / ('batch-' + token)
        with tempfile.TemporaryDirectory(prefix='ddtp-public-archive-') as tmp:
            out = Path(tmp) / 'batch'
            out.mkdir()
            (out / 'translations.json').write_text(json.dumps(chosen, ensure_ascii=False, indent=2) + '\n')
            (out / 'README.md').write_text(
                '# Public DDTP readbacks\n\nExact public text matched after the recorded ordered account reviews. '
                'Account reviews were performed by assistant/model. Signed release inclusion is a separate check.\n')
            (out / 'manifest.sha256').write_text(''.join(
                hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n'
                for p in sorted(out.iterdir())))
            import subprocess
            subprocess.run(['sha256sum', '--quiet', '-c', 'manifest.sha256'], cwd=out, check=True)
            run('gitleaks', 'dir', out, '--no-banner', '--redact')
            if (REPO / rel).exists():
                raise RuntimeError('Archive batch already exists without index')
            (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, REPO / rel)
        seen.update(r['identity_sha256'] for r in chosen)
        index_path.write_text(json.dumps(sorted(seen), indent=2) + '\n')
        git('add', '--sparse', rel.as_posix(), (base / 'index.json').as_posix())
        git('commit', '-m', PREFIX + ' ' + token)
        for _ in range(5):
            git('fetch', 'origin', 'main')
            git('rebase', 'origin/main')
            result = git('push', 'origin', 'HEAD:main', check=False)
            if result.returncode == 0:
                print('Archived', len(chosen), 'public readbacks', flush=True)
                return
            if 'non-fast-forward' not in result.stderr and 'fetch first' not in result.stderr:
                raise RuntimeError('Push failed; local commit retained for retry')
        raise RuntimeError('Remote advanced repeatedly; local commit retained')

if __name__ == '__main__':
    main()
