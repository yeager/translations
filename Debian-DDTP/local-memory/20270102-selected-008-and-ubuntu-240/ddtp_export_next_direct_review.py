#!/usr/bin/env python3
"""Prepare one exact, signed-source local review packet; never approve or submit."""
import fcntl
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

from ddtp_bind_offline_direct_selected import signed_sources
from ddtp_content_scope import requires_scope_review
from ddtp_current_description_index import package_index
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, SPOOL
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

NAME = re.compile(r'DDTP-offline-assistant-current-selected-(\d{3})\.json\Z')


def next_packet(root):
    existing = sorted(p for p in root.glob('DDTP-offline-assistant-current-selected-*.json')
                      if NAME.fullmatch(p.name))
    for path in existing:
        number = NAME.fullmatch(path.name).group(1)
        proof = root / ('malin-independent-offline-assistant-current-selected-' + number + '.json')
        if not proof.exists():
            return path, True
    number = max((int(NAME.fullmatch(p.name).group(1)) for p in existing), default=0) + 1
    if number > 999:
        raise ValueError('Review packet numbering exhausted')
    return root / f'DDTP-offline-assistant-current-selected-{number:03}.json', False


def eligible(row, source, candidate, current, signed, blocked):
    if (row.get('source_sha256') != source
        or sha(row['original_short'], row['original_long']) != source
        or candidate_sha(row) != candidate
        or row.get('description_md5') not in current.get(row['package'], set())
        or (row['package'], row.get('description_md5'), row['original_short'],
            row['original_long']) not in signed
        or requires_scope_review(row['original_short'], row['original_long'])
        or RISK.search(row['original_short'] + ' ' + row['original_long'])
        or source_held(row) or revision_blocked(row, blocked)):
        return False
    try:
        validate(dict(row, language_checked=True))
    except ValueError:
        return False
    return True


def export(root=ROOT, limit=20):
    if not 1 <= limit <= 20:
        raise ValueError('Invalid packet size')
    with (root / '.ddtp-direct-review-export.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path, resume = next_packet(root)
        qa = path.with_name(path.stem + '-alla-granskningar.json')
        if not resume:
            current, signed, blocked = package_index(), signed_sources(), blocked_revisions()
            seen = set()
            for prior in root.glob('DDTP-offline-assistant-current-selected-*.json'):
                if not NAME.fullmatch(prior.name):
                    continue
                seen.update((r['package'], r['source_sha256'], candidate_sha(r))
                            for r in json.loads(prior.read_text()))
            db = sqlite3.connect((SPOOL / 'queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True)
            selected, packages = [], set()
            try:
                for name, source, candidate, raw in db.execute(
                    "SELECT package,source,candidate,item FROM jobs WHERE status='assistant_compared' "
                    "ORDER BY rank,package,candidate"):
                    if name in packages or (name, source, candidate) in seen:
                        continue
                    row = json.loads(raw)
                    if row.get('separate_local_review_report') or not eligible(
                            row, source, candidate, current, signed, blocked):
                        continue
                    selected.append(row)
                    packages.add(name)
                    if len(selected) == limit:
                        break
            finally:
                db.close()
            if not selected:
                return None
            with path.open('x') as out:
                json.dump(selected, out, ensure_ascii=False, indent=2)
                out.write('\n')
        # A previous interrupted QA run is resumed on the same immutable packet.
        if not qa.exists():
            subprocess.run([sys.executable, str(root/'ddtp_alla_granskningar.py'), str(path)],
                           check=True, timeout=900)
        report = json.loads(qa.read_text())
        import hashlib
        if report.get('batch_sha256') != hashlib.sha256(path.read_bytes()).hexdigest():
            raise ValueError('Review packet QA is stale')
        return path


if __name__ == '__main__':
    result = export()
    print('Pending independent review:', result.name if result else 'no eligible revisions')
