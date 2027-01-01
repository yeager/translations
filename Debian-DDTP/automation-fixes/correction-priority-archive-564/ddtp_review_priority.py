"""Prioritize verified corrections of published text, then use Popcon."""
import json
import re
import csv
from functools import lru_cache
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent


def correction_keys(root=ROOT):
    keys = set()
    # Verified queue-worker edits should finish their review chain promptly.
    # The caller also matches these keys against its hash-bound quality index.
    for path in root.glob('DDTP-*-correction-*.corrections.jsonl'):
        if not re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}\.corrections\.jsonl', path.name):
            continue
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            key = tuple(row.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))
            if (all(key) and row.get('status') == 'saved' and row.get('readback_verified')
                and row.get('account') == row.get('owner_after') == 'yeager'
                and row.get('description_id')):
                keys.add(key)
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


@lru_cache(maxsize=1)
def current_signed_replacements():
    """Current Popcon description hashes already present in the signed index."""
    from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
    verify_indexes()
    signed = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
        return {r['paket']: r['beskrivnings_md5'] for r in csv.DictReader(stream, delimiter='\t')
                if r['beskrivnings_md5'] in signed}


def priority(package, row, ranks, corrections):
    key = (package, row.get('source_sha256'), candidate_sha(row))
    md5 = row.get('description_md5')
    current = current_signed_replacements().get(package) if md5 else None
    # Keep verified corrections first. Older descriptions with a signed current
    # replacement can wait behind current, still-untranslated descriptions.
    superseded = bool(current and current != md5)
    return (-1 if key in corrections else 0, int(superseded),
            ranks.get(package, 999999), package)
