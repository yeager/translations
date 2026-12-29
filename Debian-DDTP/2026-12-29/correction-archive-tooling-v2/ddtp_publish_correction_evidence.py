#!/usr/bin/env python3
"""Archive correction evidence snapshots when their recorded outcomes change."""
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, PREFIX

STEMS = ('DDTP-batch473-fix-correction-001', 'DDTP-batch473-node-correction-003',
         'DDTP-batch473-language-correction-001', 'DDTP-batch473-language-correction-002',
         'DDTP-older-language-correction-001')
SUFFIXES = ('.json', '.jsonl', '-assessment.json', '-semantic.json',
            '-alla-granskningar.json', '-l10n-lint.json', '-terminologi.sources.json',
            '-terminologi.jsonl', '.sprakcheck.jsonl', '-public.jsonl')

def records(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            break
    return out

def main():
    with (ROOT / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        if git('branch', '--show-current').stdout.strip() != 'main' or git('status', '--porcelain').stdout.strip():
            raise RuntimeError('Archive checkout must be clean on main')
        git('fetch', 'origin', 'main')
        ahead = git('log', 'origin/main..HEAD', '--format=%s').stdout.splitlines()
        if ahead:
            if not all(s.startswith(PREFIX) for s in ahead):
                raise RuntimeError('Unrecognized local commits')
            push()
        else:
            git('rebase', 'origin/main')
        comparisons = records(ROOT / 'DDTP-postsave-malin-assistant-checks.jsonl')
        changed = []
        for stem in STEMS:
            log = records(ROOT / (stem + '.jsonl'))
            if not log or log[-1].get('status') == 'attempt_started':
                continue
            keys = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')) for r in log}
            matching = [r for r in comparisons if (r.get('package'), r.get('source_sha256'),
                        r.get('candidate_sha256')) in keys and r.get('account_session') == 'malin']
            public = records(ROOT / (stem + '-public.jsonl'))
            files = [ROOT / (stem + suffix) for suffix in SUFFIXES
                     if (ROOT / (stem + suffix)).is_file() and suffix != '-public.jsonl']
            # Public checks can append identical outcomes repeatedly. Retain the latest
            # result per revision, and ignore timestamps for change detection.
            latest = {}
            for r in public:
                latest[(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))] = r
            pub = list(latest.values())
            normalized = [{k:v for k,v in r.items() if k != 'timestamp'} for r in pub]
            h = hashlib.sha256()
            for p in sorted(files):
                h.update(p.name.encode()); h.update(p.read_bytes())
            h.update(json.dumps(matching, sort_keys=True).encode())
            h.update(json.dumps(normalized, sort_keys=True).encode())
            rel = Path('Debian-DDTP/2026-12-29/correction-evidence') / stem / h.hexdigest()[:16]
            if git('cat-file', '-e', 'HEAD:' + rel.as_posix(), check=False).returncode == 0:
                continue
            with tempfile.TemporaryDirectory(prefix='ddtp-correction-') as tmp:
                out = Path(tmp) / 'snapshot'
                out.mkdir()
                for p in files:
                    shutil.copy2(p, out / p.name)
                (out / 'separate-comparison.json').write_text(json.dumps(matching, ensure_ascii=False, indent=2)+'\n')
                (out / 'public-latest.json').write_text(json.dumps(pub, ensure_ascii=False, indent=2)+'\n')
                (out / 'README.md').write_text('# Correction evidence\n\nLocal checks, owner save receipts, separate comparison and public checks are distinct. Pending or different public text does not establish publication.\n')
                (out / 'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir())))
                run('gitleaks', 'dir', out, '--no-banner', '--redact')
                (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(out, REPO / rel)
            git('add', '--sparse', rel.as_posix())
            changed.append(stem)
        if changed:
            git('commit', '-m', PREFIX + 'correction evidence')
            push()
            print('Archived:', ', '.join(changed), flush=True)

if __name__ == '__main__':
    main()
