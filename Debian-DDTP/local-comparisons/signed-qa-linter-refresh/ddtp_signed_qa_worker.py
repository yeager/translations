#!/usr/bin/env python3
"""Run the five local tools on signed published translations, without submitting."""
import argparse
import csv
import fcntl
import hashlib
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_signed_published_sources import INDEX, signed_pairs
from ddtp_alla_granskningar import lint_report_current

ROOT = Path(__file__).resolve().parent



def plan_batches(allowed, folder, ranks):
    """Keep verified batches intact and rank unprocessed descriptions by Popcon."""
    def batch_path(index):
        return folder / f'DDTP-signed-qa-inventory-{index:03d}.json'

    def key(row):
        return row['description_md5']

    by_id = {key(r): r for r in allowed}
    if len(by_id) != len(allowed):
        raise ValueError('Duplicate signed description')
    size = (len(allowed) + 99) // 100
    used = set()
    frozen = set()
    for i in range(size):
        path = batch_path(i)
        report = path.with_name(path.stem + '-alla-granskningar.json')
        try:
            raw = path.read_bytes()
            data = json.loads(report.read_text())
            rows = json.loads(raw)
            ids = {key(r) for r in rows}
            if (data['batch_sha256'] != hashlib.sha256(raw).hexdigest()
                    or data['total'] != len(rows) or len(ids) != len(rows)
                    or not ids <= by_id.keys() or ids & used):
                continue
            # The signed release is immutable. Also verify the actual pair.
            if any(any(r.get(k) != by_id[key(r)].get(k) for k in
                       ('source_sha256', 'candidate_short', 'candidate_long'))
                   for r in rows):
                continue
            used.update(ids)
            frozen.add(i)
        except (OSError, ValueError, KeyError, TypeError):
            continue
    remaining = sorted((r for r in allowed if key(r) not in used),
                       key=lambda r: (ranks.get(r['package'], 2147483647), r['package'], key(r)))
    paths = []
    offset = 0
    for i in range(size):
        path = batch_path(i)
        paths.append(path)
        if i in frozen:
            continue
        rows = remaining[offset:offset+100]
        offset += len(rows)
        if not rows:
            raise ValueError('Empty unprocessed batch')
        output = [dict(r, advisory_only=True, language_checked=False,
                       second_pass_checked=False, signed_source_checked=True,
                       release_sha256=folder.name) for r in rows]
        try:
            unchanged = json.loads(path.read_text()) == output
        except (OSError, ValueError):
            unchanged = False
        if not unchanged:
            write_json(path, output)
    if offset != len(remaining):
        raise ValueError('Inventory planning mismatch')
    return paths

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batches', type=int, default=1)
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    if not 1 <= args.batches <= 10:
        parser.error('batches must be 1..10')
    if not 1 <= args.workers <= 3:
        parser.error('workers must be 1..3')
    with (ROOT / '.ddtp-signed-qa.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        pairs = signed_pairs()
        release = hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
        folder = ROOT / '.ddtp-signed-qa' / release
        folder.mkdir(parents=True, exist_ok=True)
        allowed = [r for _, r in sorted(pairs.items())
                   if not requires_scope_review(r['original_short'], r['original_long'])
                   and not RISK.search(r['original_short'] + ' ' + r['original_long'])]
        try:
            with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
                ranks = {r['paket']: int(r['popcon_rank'])
                         for r in csv.DictReader(stream, delimiter='\t')}
        except (OSError, ValueError, KeyError):
            ranks = {}
        paths = plan_batches(allowed, folder, ranks)
        completed = []
        todo = []
        for path in paths:
            report = path.with_name(path.stem + '-alla-granskningar.json')
            try:
                data = json.loads(report.read_text())
                if (data['batch_sha256'] != hashlib.sha256(path.read_bytes()).hexdigest()
                        or data['total'] != len(json.loads(path.read_text()))
                        or not lint_report_current(path.with_name(path.stem + '-l10n-lint.json'),
                                                   data['batch_sha256'])
                        or data.get('linter_revision') != json.loads(
                            path.with_name(path.stem + '-l10n-lint.json').read_text()).get('linter_revision')):
                    raise ValueError('stale report')
                completed.append(data)
            except (OSError, ValueError, KeyError):
                todo.append(path)
        def check_batch(path):
            subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), '--reuse', str(path)],
                           cwd=ROOT, check=True, timeout=3600)
            report = path.with_name(path.stem + '-alla-granskningar.json')
            data = json.loads(report.read_text())
            if data['batch_sha256'] != hashlib.sha256(path.read_bytes()).hexdigest():
                raise RuntimeError('QA report mismatch')
            return data
        # Each batch has distinct output files. The outer lock still prevents
        # competing inventory planners and the tools remain entirely local.
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            completed.extend(pool.map(check_batch, todo[:args.batches]))
        status = dict(release_sha256=release, signed_pairs=len(pairs), in_scope=len(allowed),
            scope_held=len(pairs)-len(allowed), tool_checked=sum(r['total'] for r in completed),
            current_five_tool_reports=sum(r['all_five_reports_current'] for r in completed),
            lint_errors=sum(r['lint_errors'] for r in completed),
            lint_warnings=sum(r['lint_warnings'] for r in completed), checked_at=time.time(),
            semantic_review=False, publication_changed=False, folder=str(folder))
        write_json(ROOT / 'DDTP-signed-qa-status.json', status)
        print(json.dumps(status), flush=True)


if __name__ == '__main__':
    main()
