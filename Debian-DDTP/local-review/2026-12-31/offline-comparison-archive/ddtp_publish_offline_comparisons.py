#!/usr/bin/env python3
"""Archive exact local semantic comparisons with their evidence and limitations."""
import fcntl
import hashlib
import json
import sqlite3
import tempfile
import shutil
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_workbench_semantic_stage import comparison_metadata

DB = ROOT / '.ddtp-offline-review/queue.sqlite3'
PREFIX = 'Archive DDTP local comparisons '


def record(name, source, candidate, raw):
    entry = json.loads(raw or '{}')
    item = entry.get('item', {})
    if (item.get('package') != name or item.get('source_sha256') != source
        or sha(item.get('original_short', ''), item.get('original_long', '')) != source
        or candidate_sha(item) != candidate
        or entry.get('package') != name or entry.get('source_sha256') != source
        or entry.get('candidate_sha256') != candidate):
        return None
    metadata = comparison_metadata(entry)
    manual = (entry.get('status') == 'local_assistant_compared'
              and isinstance(entry.get('manual_note'), str) and entry['manual_note'].strip())
    if not manual and not (entry.get('status') == 'compared' and metadata['second_pass_checked']):
        return None
    return dict(package=name, source_sha256=source, candidate_sha256=candidate,
                comparison=entry, metadata=metadata,
                publication_verified=False, independent_account_review=False)


def main():
    if not DB.exists():
        return
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        sync_archive()
        paths = git('ls-tree', '-r', '--name-only', 'HEAD', '--',
                    'Debian-DDTP/local-comparisons').stdout.splitlines()
        done = {Path(p).stem for p in paths if p.endswith('.json')}
        db = sqlite3.connect(DB.resolve().as_uri() + '?mode=ro', uri=True)
        try:
            rows = db.execute("SELECT package,source,candidate,evidence FROM jobs "
                "WHERE status IN ('assistant_compared','local_compared','staged','staging') "
                "ORDER BY rank,package")
            with tempfile.TemporaryDirectory(prefix='ddtp-comparisons-') as tmp:
                out = Path(tmp) / 'records'
                out.mkdir()
                count = 0
                for name, source, candidate, raw in rows:
                    key = hashlib.sha256(json.dumps([name, source, candidate]).encode()).hexdigest()
                    if key in done:
                        continue
                    entry = record(name, source, candidate, raw)
                    if entry is None:
                        continue
                    (out / (key + '.json')).write_text(json.dumps(entry, ensure_ascii=False, indent=2) + '\n')
                    count += 1
                    if count >= 50:
                        break
                if not count:
                    print('No new local comparisons', flush=True)
                    return
                (out / 'README.md').write_text('# Local DDTP comparisons\n\n'
                    'Source comparisons and their evidence are recorded here. '
                    'Account approvals and archive publication require separate verification.\n')
                manifest = out / 'SHA256SUMS'
                manifest.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' +
                    p.name + '\n' for p in sorted(out.iterdir()) if p.is_file()))
                run('gitleaks', 'dir', out, '--no-banner', '--redact')
                token = hashlib.sha256(manifest.read_bytes()).hexdigest()[:16]
                rel = Path('Debian-DDTP/local-comparisons') / token
                dest = REPO / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(out, dest)
            git('add', '--sparse', rel.as_posix())
            git('commit', '-m', PREFIX + token)
            push()
            print('Archived local comparisons', count, token, flush=True)
        finally:
            db.close()


if __name__ == '__main__':
    main()
