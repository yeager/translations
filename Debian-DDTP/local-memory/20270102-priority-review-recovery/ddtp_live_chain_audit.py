#!/usr/bin/env python3
"""Audit exact archive submissions with ordered account receipts and public readback."""
import json
import hashlib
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


def audit(saved_rows, review_rows, checks, passes, now, different_rows=()):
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
    verified_set = set(verified)
    different = set()
    for row in different_rows:
        key = (row.get('package'), row.get('source_sha256'),
               row.get('older_candidate_sha256'))
        chain = ordered.get(key)
        if (key in verified_set or chain is None or row.get('read_only') is not True
            or row.get('status') != 'public_matches_signed_text'
            or row.get('description_id') != chain[0]
            or row.get('public_candidate_sha256') in (None, key[2])
            or row.get('signed_candidate_sha256') in (None, key[2])):
            continue
        checked = row.get('checked_at')
        if isinstance(checked, (int, float)) and checked >= chain[1]:
            different.add(key)
    return dict(scope='archive submission journal; live public readback, not signed archive',
                saved_revisions=len(saved), ordered_review_chains=len(ordered),
                public_exact_after_chain=len(verified),
                public_different_after_chain=len(different),
                awaiting_public_readback=len(ordered)-len(verified)-len(different))


def current_different_rows():
    """Use only the exact signed-release and triage-bound read-only snapshot."""
    path = ROOT/'DDTP-signed-other-top20-live-reconciliation-001.json'
    triage = ROOT/'DDTP-signed-other-priority-triage-001.json'
    if not path.exists() or not triage.exists():
        return []
    report = json.loads(path.read_text())
    if report.get('triage_sha256') != hashlib.sha256(triage.read_bytes()).hexdigest():
        return []
    from ddtp_build_debian_fallback import INDEX
    if report.get('signed_release_sha256') != hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest():
        return []
    original = {r['package']: r for r in json.loads(triage.read_text()).get('targeted_rows', [])}
    return [r for r in report.get('rows', []) if
            r.get('package') in original
            and r.get('source_sha256') == original[r['package']]['source_sha256']
            and r.get('older_candidate_sha256') == original[r['package']]['older_live_candidate_sha256']
            and r.get('signed_candidate_sha256') == original[r['package']]['signed_candidate_sha256']
            and r.get('signed_description_md5') == original[r['package']]['description_md5']]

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
                   load_passes(), time.time(), current_different_rows())
    write_json(ROOT/'DDTP-live-chain-audit.json', result)
    print(json.dumps(result, ensure_ascii=False))

if __name__ == '__main__':
    main()
