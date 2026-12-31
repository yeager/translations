#!/usr/bin/env python3
"""Audit offline publication flags against signed Swedish candidate text."""
import argparse
import json
import sqlite3
import time
from pathlib import Path
from ddtp_offline_live_lookup import existing_translation_status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    db = sqlite3.connect(root / '.ddtp-offline-review/queue.sqlite3')
    results = []
    try:
        for name, source, candidate, raw, evidence in db.execute(
                "SELECT package,source,candidate,item,evidence FROM jobs WHERE status='already_published'").fetchall():
            item = json.loads(raw)
            status = existing_translation_status(item)
            results.append(dict(package=name, source_sha256=source,
                                candidate_sha256=candidate, status=status))
            if args.apply and status != 'already_published':
                note = json.loads(evidence) if evidence else {}
                note['signed_publication_audit'] = dict(
                    checked_at=time.time(), reason='Exact candidate absent from signed Swedish index or source identity mismatch')
                with db:
                    db.execute("UPDATE jobs SET status='needs_check', evidence=? WHERE package=? AND source=? AND candidate=? AND status='already_published'",
                               (json.dumps(note, ensure_ascii=False), name, source, candidate))
    finally:
        db.close()
    report = dict(checked_at=time.time(), applied=args.apply, rows=results)
    path = root / '.ddtp-offline-review/offline-publication-status-audit.json'
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)
    print('Exact signed candidates', sum(r['status']=='already_published' for r in results),
          'require review', sum(r['status']=='needs_check' for r in results),
          'applied', args.apply)


if __name__ == '__main__':
    main()
