#!/usr/bin/env python3
"""Audit exact archive submissions with ordered account receipts and public readback."""
import json
from datetime import datetime
from pathlib import Path
from ddtp_account_language_pass import load_passes
from ddtp_autonomous_intake import write_json
from ddtp_verified_completion import chain_for, identity, receipts

ROOT = Path(__file__).resolve().parent

def lines(path):
    if not path.exists():
        return []
    # Ignore an incomplete append, while surfacing malformed completed records.
    return [json.loads(line) for line in path.read_text().split('\n')[:-1] if line]

def ordered_chains(saved_rows, review_rows, passes, now):
    saved = {}
    for row in saved_rows:
        if row.get('status') == 'saved_verified' and all(identity(row)) and row.get('description_id'):
            saved[identity(row)] = row
    reviews = {}
    for row in review_rows:
        reviews.setdefault(identity(row), []).append(row)
    ordered = {}
    for key, submission in saved.items():
        chain = chain_for(key, reviews.get(key, []), now, passes, require_human_attestation=False)
        if not chain:
            continue
        submitted_at = submission.get('timestamp')
        if not isinstance(submitted_at, (int, float)) or submitted_at > chain[0]['timestamp']:
            continue
        desc = submission['description_id']
        if chain[-1].get('description_id') == desc:
            ordered[key] = (desc, chain[-1]['timestamp'])
    return saved, ordered


def audit(saved_rows, review_rows, checks, passes, now):
    saved, ordered = ordered_chains(saved_rows, review_rows, passes, now)
    public = {}
    for row in checks:
        if row.get('status') != 'verified' or row.get('submitted') is not True:
            continue
        try:
            stamp = datetime.fromisoformat(row['timestamp_utc']).timestamp()
        except (KeyError, TypeError, ValueError):
            continue
        key = (identity(row), row.get('description_id'))
        public[key] = max(public.get(key, 0), stamp)
    verified = [key for key, (desc, stamp) in ordered.items()
                if public.get((key, desc), 0) >= stamp]
    return dict(scope='archive submission journal; live public readback, not signed archive',
                saved_revisions=len(saved), ordered_review_chains=len(ordered),
                public_exact_after_chain=len(verified),
                awaiting_public_readback=len(ordered)-len(verified))

def main():
    import time
    saved = lines(ROOT/'DDTP-archive-yeager-submissions.jsonl')
    saved.extend(r for r in lines(ROOT/'DDTP-office-followup-reviews.jsonl')
                 if r.get('account') == 'yeager' and r.get('status') == 'saved_verified')
    checks = lines(ROOT/'DDTP-archive-publication-checks.jsonl')
    checks.extend(lines(ROOT/'DDTP-office-followup-public.jsonl'))
    from datetime import timezone
    for row in lines(ROOT/'DDTP-terminal-public-readbacks.jsonl'):
        if (row.get('status') == 'verified' and isinstance(row.get('checked_at'), (int, float))
                and row.get('description_id')
                and row.get('url') == f"https://ddtp.debian.org/ddt.cgi?desc_id={row['description_id']}&language=sv"):
            checks.append(dict(row, submitted=True, timestamp_utc=datetime.fromtimestamp(
                row['checked_at'], timezone.utc).isoformat()))
    result = audit(saved, receipts(ROOT), checks,
                   load_passes(), time.time())
    write_json(ROOT/'DDTP-live-chain-audit.json', result)
    print(json.dumps(result, ensure_ascii=False))

if __name__ == '__main__':
    main()
