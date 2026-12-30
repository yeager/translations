"""Prioritize verified corrections of published text, then use Popcon."""
import json
import re
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent


def correction_keys(root=ROOT):
    keys = set()
    for package, filename in (
        ('libnftables1', 'DDTP-nftables-owner-correction.jsonl'),
        ('libdw-dev', 'DDTP-libdw-owner-correction.jsonl'),
    ):
        targeted = root / filename
        if not targeted.exists():
            continue
        latest = {}
        for line in targeted.read_text().splitlines():
            try:
                r = json.loads(line)
                latest[r.get('package')] = r
            except ValueError:
                continue
        for n, r in latest.items():
            key = (n, r.get('source_sha256'), r.get('candidate_sha256'))
            if (n == package and all(key) and r.get('status') == 'saved'
                    and r.get('account') == 'yeager' and r.get('owner_after') == 'yeager'):
                keys.add(key)
    # Signed-release corrections are new owner revisions too. Prioritize only
    # receipts whose saved text was read back successfully.
    force = root / 'DDTP-signed-force-submissions.jsonl'
    if force.exists():
        latest = {}
        for line in force.read_text().splitlines():
            try:
                r = json.loads(line)
                key = (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
                latest[key] = r
            except ValueError:
                continue
        for key, r in latest.items():
            if (all(key) and r.get('status') == 'saved_verified'
                    and r.get('account') == 'yeager' and r.get('description_id')):
                keys.add(key)
    for path in root.glob('DDTP-signed-live-correction-*.jsonl'):
        if not re.fullmatch(r'DDTP-signed-live-correction-\d{3}\.jsonl', path.name):
            continue
        for line in path.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if (r.get('status') == 'saved' and r.get('account') == 'yeager'
                    and r.get('owner_after') == 'yeager' and r.get('description_id')):
                keys.add((r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')))
    findings = root / 'DDTP-signed-correction-findings.jsonl'
    if findings.exists():
        for line in findings.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if (r.get('status') == 'already_corrected_pending_review'
                    and all(r.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))):
                keys.add((r['package'], r['source_sha256'], r['candidate_sha256']))
    return keys


def priority(package, row, ranks, corrections):
    key = (package, row.get('source_sha256'), candidate_sha(row))
    return (-1 if key in corrections else 0, ranks.get(package, 999999), package)
