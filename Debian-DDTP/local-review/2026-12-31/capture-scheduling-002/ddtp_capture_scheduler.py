#!/usr/bin/env python3
"""Replenish read-only live source snapshots for separate language review."""
import fcntl
import json
import re
import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha

ROOT = Path(__file__).resolve().parent
PROV = ROOT / '.ddtp-review-provenance/2026-12-27'
STATUS = ROOT / 'DDTP-live-capture-status.json'
BACKLOG_LIMIT = 600


def next_batch_id(root, provenance):
    """Reserve IDs across capture files and existing review artifacts."""
    used = set()
    for path in provenance.glob('live-candidates-b*.json'):
        match = re.fullmatch(r'live-candidates-b(\d{6})\.json', path.name)
        if match:
            used.add(int(match.group(1)))
    for path in root.glob('DDTP-live-manual-review-b*'):
        match = re.match(r'DDTP-live-manual-review-b(\d{6})(?:[.-]|$)', path.name)
        if match:
            used.add(int(match.group(1)))
    number = max(used, default=22) + 1
    if number > 999999:
        raise RuntimeError('No unused sequential capture IDs remain')
    return f'b{number:06d}'


def locally_compared_revisions():
    """Return exact locally compared revisions for capture scheduling only."""
    path = ROOT / '.ddtp-live-semantic.sqlite3'
    result = set()
    # Manual source comparisons are useful for intake scheduling too. They
    # remain advisory and never create an account review or approval.
    for batch in ROOT.glob('DDTP-malin-priority-comparisons-0[0-9][0-9].json'):
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        try:
            raw = batch.read_bytes()
            qa = json.loads(report.read_text())
            import hashlib
            if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
                continue
            checks = {r['package']: r for r in qa['rows']}
            for row in json.loads(raw):
                check = checks.get(row['package'], {})
                source = sha(row['original_short'], row['original_long'])
                target = candidate_sha(row)
                if (row.get('comparison') == 'equivalent' and row.get('comparison_note')
                        and row.get('source_sha256') == source == check.get('source_sha256')
                        and row.get('candidate_sha256') == target == check.get('candidate_sha256')
                        and check.get('all_five_reports_current') and not check.get('lint_errors')):
                    result.add((row['package'], source, target))
        except (OSError, KeyError, TypeError, ValueError):
            continue
    # A corrected revision also resolves the captured predecessor for intake
    # when the saved text was read back exactly. This is still advisory.
    for receipt in ROOT.glob('DDTP-priority-verification-0[0-9][0-9].json'):
        suffix = receipt.stem.rsplit('-', 1)[-1]
        batch = ROOT / f'DDTP-malin-priority-proposals-{suffix}.json'
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        try:
            import hashlib
            raw = batch.read_bytes()
            qa = json.loads(report.read_text())
            if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
                continue
            checks = {r['package']: r for r in qa['rows']}
            verified = {r['package']: r for r in json.loads(receipt.read_text())}
            for row in json.loads(raw):
                check, proof = checks.get(row['package'], {}), verified.get(row['package'], {})
                source = sha(row['original_short'], row['original_long'])
                target = candidate_sha(row)
                if (proof.get('saved_exact') is True and proof.get('source_sha256') == source
                        and proof.get('candidate_sha256') == target
                        and check.get('source_sha256') == source
                        and check.get('candidate_sha256') == target
                        and check.get('all_five_reports_current') and not check.get('lint_errors')
                        and row.get('previous_sha256')):
                    result.add((row['package'], source, row['previous_sha256']))
                    result.add((row['package'], source, target))
        except (OSError, KeyError, TypeError, ValueError):
            continue
    if not path.exists():
        return result
    with sqlite3.connect(f'file:{path}?mode=ro', uri=True) as db:
        for (raw,) in db.execute(
                "SELECT evidence FROM comparisons WHERE version=? AND verdict='equivalent'",
                ('live-source-comparison-v1',)):
            try:
                e = json.loads(raw)
                row, qa = e['snapshot'], e['qa']
                source = sha(row['original_short'], row['original_long'])
                target = candidate_sha(row)
                count = 2 + len(re.findall(r'\n[ \t]*\.[ \t]*\n', row['original_long'].strip()))
                def complete(segments):
                    return (isinstance(segments, list) and len(segments) == count
                            and all(s.get('index') == i and s.get('verdict') == 'equivalent'
                                    and isinstance(s.get('reason'), str) and s['reason'].strip()
                                    for i, s in enumerate(segments)))
                if (e.get('method') == 'two local model prompts'
                        and e.get('model') == 'qwen3-local' and not e.get('ddtss_action')
                        and e.get('source_sha256') == source == qa.get('source_sha256')
                        and e.get('candidate_sha256') == target == qa.get('candidate_sha256')
                        and qa.get('package') == row['package']
                        and qa.get('all_five_reports_current') and not qa.get('lint_errors')
                        and complete(e.get('first')) and complete(e.get('second'))):
                    result.add((row['package'], source, target))
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
    return result


def attested_malin_reviews():
    """Only confirmed, self-attested reviews clear the independent review queue."""
    path = ROOT / 'DDTP-attested-live-reviews.jsonl'
    if not path.exists():
        return set()
    result = set()
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
            before, after = row.get('review_count_before'), row.get('review_count_after')
            verified = (row.get('status') == 'reviewed' and isinstance(before, int)
                        and isinstance(after, int) and after > before) or (
                            row.get('status') == 'published' and bool(row.get('description_id')))
            if row.get('account') == 'malin' and row.get('review_method') == 'self_attested_human' and verified:
                result.add(tuple(row[k] for k in ('package', 'source_sha256', 'candidate_sha256')))
        except (ValueError, KeyError, TypeError):
            continue
    return result


def main():
    with (ROOT / '.ddtp-capture-scheduler.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        files = sorted(PROV.glob('live-candidates-b[0-9]*.json'))
        used, waiting = set(), set()
        accepted = attested_malin_reviews()
        compared = locally_compared_revisions()
        capture_processed = accepted | compared
        for path in files:
            batch = path.stem.removeprefix('live-candidates-')
            if not re.fullmatch(r'b\d{6}', batch):
                continue
            used.add(int(batch[1:]))
            packet = ROOT / f'DDTP-live-manual-review-{batch}.json'
            if packet.exists():
                for r in json.loads(packet.read_text()).get('rows', []):
                    if (r['package'], r['source_sha256'], r['candidate_sha256']) not in capture_processed:
                        waiting.add(r['package'])
            else:
                for r in json.loads(path.read_text()):
                    key = (r['package'], sha(r['original_short'], r['original_long']), candidate_sha(r))
                    if key not in capture_processed:
                        waiting.add(r['package'])
        if len(waiting) >= BACKLOG_LIMIT:
            write_json(STATUS, dict(state='review_backlog_full', waiting=len(waiting), checked_at=time.time()))
            return
        try:
            previous = json.loads(STATUS.read_text())
        except (OSError, ValueError):
            previous = {}
        if (previous.get('state') in ('no_candidates', 'capture_error')
                and time.time() - previous.get('checked_at', 0) < 3600):
            return
        # A manually started capture may predate the shared capture lock.
        active = subprocess.run(['systemctl', '--user', 'list-units', 'ddtp-capture-b*.service',
                                 '--state=active,activating', '--no-legend', '--no-pager'],
                                capture_output=True, text=True, timeout=30)
        if active.returncode or active.stdout.strip():
            write_json(STATUS, dict(state='capture_running', waiting=len(waiting), checked_at=time.time()))
            return
        batch = next_batch_id(ROOT, PROV)
        write_json(STATUS, dict(state='capturing', batch=batch, waiting=len(waiting), checked_at=time.time()))
        try:
            result = subprocess.run([sys.executable, '-u', str(ROOT / 'ddtp_fetch_live_review_candidates.py'),
                                     '--batch', batch, '--limit', str(min(20, BACKLOG_LIMIT-len(waiting)))],
                                    cwd=ROOT, timeout=1800)
            code = result.returncode
        except subprocess.TimeoutExpired:
            code = 124
        snapshot = PROV / f'live-candidates-{batch}.json'
        captured = len(json.loads(snapshot.read_text())) if snapshot.exists() else 0
        state = 'capture_error' if code else ('captured' if captured else 'no_candidates')
        write_json(STATUS, dict(state=state, captured=captured,
                                batch=batch, waiting=len(waiting), returncode=code,
                                checked_at=time.time()))
        if code:
            raise SystemExit(code)


if __name__ == '__main__':
    main()
