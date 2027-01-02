#!/usr/bin/env python3
"""Archive correction evidence snapshots when their recorded outcomes change."""
from ddtp_publish_reviewed_batches import sync_archive
import fcntl
import hashlib
import json
import shutil
import subprocess
import tempfile
import re
from datetime import datetime
from pathlib import Path
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, PREFIX
from ddtp_queue_correct_worker import sha, candidate_sha

STEMS = ('DDTP-batch473-fix-correction-001', 'DDTP-batch473-node-correction-003',
         'DDTP-batch473-language-correction-001', 'DDTP-batch473-language-correction-002',
         'DDTP-older-language-correction-001')
PRIORITY_STEMS = ('DDTP-targeted-live-priority-470', 'DDTP-targeted-live-priority-471',
                  'DDTP-targeted-live-priority-472', 'DDTP-targeted-live-priority-473',
                  'DDTP-targeted-live-priority-474', 'DDTP-targeted-live-priority-475',
                  'DDTP-targeted-live-priority-476', 'DDTP-targeted-live-priority-477',
                  'DDTP-targeted-live-priority-478', 'DDTP-targeted-live-priority-479',
                  'DDTP-targeted-live-priority-480', 'DDTP-targeted-live-priority-482')
SUFFIXES = ('.json', '.jsonl', '-assessment.json', '-semantic.json',
            '.corrections.jsonl',
            '-alla-granskningar.json', '-l10n-lint.json', '-terminologi.sources.json',
            '-terminologi.jsonl', '.sprakcheck.jsonl', '-public.jsonl', '-comparisons.jsonl')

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


def verified_priority_saves(stem, root):
    """Require a complete hash-bound QA batch and verified owner saves."""
    batch = root / (stem + '.json')
    report = root / (stem + '-alla-granskningar.json')
    journal = root / (stem + '.jsonl')
    if not all(p.is_file() for p in (batch, report, journal)):
        return []
    raw = batch.read_bytes()
    qa = json.loads(report.read_text())
    if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
        return []
    checks = {q['package']: q for q in qa['rows']}
    log = records(journal)
    saves = []
    for row in json.loads(raw):
        q = checks.get(row['package'], {})
        source, candidate = row.get('source_sha256'), candidate_sha(row)
        if (sha(row['original_short'], row['original_long']) != source
            or q.get('source_sha256') != source or q.get('candidate_sha256') != candidate
            or not q.get('all_five_reports_current') or q.get('lint_errors')):
            return []
        valid = [r for r in log if r.get('package') == row['package']
                 and r.get('phase') == 'send' and r.get('status') == 'saved'
                 and r.get('account') == 'yeager'
                 and r.get('owner_before') == r.get('owner_after') == 'yeager'
                 and r.get('source_sha256') == source
                 and r.get('candidate_sha256') == candidate
                 and r.get('old_translation_sha256') == row.get('previous_sha256')
                 and r.get('timestamp', 0) > 0]
        if not valid:
            return []
        saves.append(max(valid, key=lambda r: r['timestamp']))
    return saves

def main():
    with (REPO / '.ddtp-archive-publisher.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        sync_archive()
        comparisons = records(ROOT / 'DDTP-postsave-malin-assistant-checks.jsonl')
        changed = []
        from ddtp_archive_public_correction_evidence import evidence_files, manifest
        from ddtp_archive_signed_correction_evidence import signed_snapshots
        from ddtp_public_correction_queue import QUEUE
        for stem, files, receipts in signed_snapshots(ROOT):
            receipt_bytes = (json.dumps(receipts, ensure_ascii=False, indent=2) + '\n').encode()
            digest = hashlib.sha256(manifest(files).encode() + receipt_bytes).hexdigest()[:16]
            date = datetime.fromtimestamp(max(r['timestamp'] for r in receipts)).date().isoformat()
            rel = Path('Debian-DDTP') / date / 'signed-correction-evidence' / stem / digest
            if git('cat-file', '-e', 'HEAD:' + rel.as_posix(), check=False).returncode == 0:
                continue
            with tempfile.TemporaryDirectory(prefix='ddtp-signed-evidence-') as tmp:
                out = Path(tmp) / 'snapshot'
                out.mkdir()
                for path in files:
                    shutil.copy2(path, out / path.name)
                (out / 'verified-save-receipts.json').write_bytes(receipt_bytes)
                (out / 'README.md').write_text('# Signed correction evidence\n\n'
                    'Receipts document exact Yeager saves and readback. The batch also '
                    'contains proposals without verified saves. Local comparisons do '
                    'not establish independent approval or signed publication.\n')
                (out / 'manifest.sha256').write_text(manifest(list(out.iterdir())))
                subprocess.run(['sha256sum', '--quiet', '-c', 'manifest.sha256'], cwd=out, check=True)
                run('gitleaks', 'dir', out, '--no-banner', '--redact')
                (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(out, REPO / rel)
            git('add', '--sparse', rel.as_posix())
            changed.append(stem)
        for entry in json.loads(QUEUE.read_text()) if QUEUE.exists() else []:
            if not (ROOT / entry['receipt']).is_file():
                continue
            try:
                files = evidence_files(entry, ROOT)
            except (OSError, ValueError, KeyError) as exc:
                print('Incomplete public correction evidence', entry.get('package'), type(exc).__name__, flush=True)
                continue
            if not files:
                continue
            receipt = records(ROOT / entry['receipt'])
            date = datetime.fromtimestamp(receipt[-1]['timestamp']).date().isoformat()
            digest = hashlib.sha256(manifest(files).encode()).hexdigest()[:16]
            rel = Path('Debian-DDTP') / date / 'public-correction-evidence' / str(entry['description_id']) / digest
            if git('cat-file', '-e', 'HEAD:' + rel.as_posix(), check=False).returncode == 0:
                continue
            with tempfile.TemporaryDirectory(prefix='ddtp-public-evidence-') as tmp:
                out = Path(tmp) / 'snapshot'
                out.mkdir()
                for path in files:
                    shutil.copy2(path, out / path.name)
                (out / 'README.md').write_text(
                    '# Public correction evidence\n\n'
                    'Exact owner save and readback are recorded. Local semantic and tool checks '
                    'do not establish independent account approval or archive publication. '
                    'Signed-source attestation, where recorded, is in the comparison report.\n')
                (out / 'manifest.sha256').write_text(manifest(list(out.iterdir())))
                subprocess.run(['sha256sum', '--quiet', '-c', 'manifest.sha256'], cwd=out, check=True)
                run('gitleaks', 'dir', out, '--no-banner', '--redact')
                (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(out, REPO / rel)
            git('add', '--sparse', rel.as_posix())
            changed.append('public-' + str(entry['description_id']))
        queue_stems = []
        for path in ROOT.glob('DDTP-*-correction-*.corrections.jsonl'):
            if re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}\.corrections\.jsonl', path.name):
                queue_stems.append(path.name.removesuffix('.corrections.jsonl'))
        for stem in (*STEMS, *sorted(queue_stems), *PRIORITY_STEMS):
            journal = ROOT / (stem + ('.corrections.jsonl' if stem in queue_stems else '.jsonl'))
            log = records(journal)
            if stem in PRIORITY_STEMS:
                log = verified_priority_saves(stem, ROOT)
            if stem in queue_stems:
                log = [r for r in log if r.get('status') == 'saved' and r.get('readback_verified')
                       and r.get('account') == 'yeager' and r.get('description_id')]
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
            date = (datetime.fromtimestamp(max(r['timestamp'] for r in log)).date().isoformat()
                    if stem in queue_stems or stem in PRIORITY_STEMS else '2026-12-29')
            rel = Path('Debian-DDTP') / date / 'correction-evidence' / stem / h.hexdigest()[:16]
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
