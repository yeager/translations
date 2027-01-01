"""Import exact pending revisions with observed account markers, without inventing receipts."""
import hashlib
import json
import re
import time
from functools import lru_cache
from ddtp_queue_correct_worker import candidate_sha, sha


@lru_cache(maxsize=4)
def observations(root):
    return tuple(_observations(root))


def _observations(root):
    from ddtp_current_description_index import package_index
    files = sorted(p for p in root.glob('DDTP-observed-pending-???.json')
                   if re.fullmatch(r'DDTP-observed-pending-\d{3}\.json', p.name))
    if not files:
        return
    current = package_index()
    for batch in files:
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        marker = batch.with_name(batch.stem + '-observations.json')
        if not report.exists() or not marker.exists():
            continue
        raw = batch.read_bytes()
        qa, obs = json.loads(report.read_text()), json.loads(marker.read_text())
        if (qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest()
                or obs.get('batch_sha256') != qa['batch_sha256'] or obs.get('read_only') is not True):
            continue
        source_name = obs.get('source_batch', '')
        if not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', source_name):
            continue
        source_raw = (root / source_name).read_bytes()
        if hashlib.sha256(source_raw).hexdigest() != obs.get('source_batch_sha256'):
            continue
        source = {r['package']: r for r in json.loads(source_raw)}
        checks = {r['package']: r for r in qa['rows']}
        for row in json.loads(raw):
            name = row['package']
            q, original = checks.get(name, {}), source.get(name, {})
            if (not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256') != row.get('source_sha256')
                or q.get('candidate_sha256') != candidate_sha(row)
                or not row.get('description_id')
                or row.get('description_md5') not in current.get(name, set())
                or sha(row['original_short'], row['original_long']) != row.get('source_sha256')
                or any(row.get(k) != original.get(k) for k in (
                    'source_sha256', 'candidate_short', 'candidate_long', 'release_sha256',
                    'signed_inventory', 'signed_inventory_sha256', 'signed_previous_sha256'))):
                continue
            release, inventory = row['release_sha256'], row['signed_inventory']
            if not (re.fullmatch(r'[0-9a-f]{64}', release)
                    and re.fullmatch(r'DDTP-signed-qa-inventory-\d{3}\.json', inventory)):
                continue
            inv = (root / '.ddtp-signed-qa' / release / inventory).read_bytes()
            if hashlib.sha256(inv).hexdigest() != row['signed_inventory_sha256']:
                continue
            old = next((r for r in json.loads(inv) if r['package'] == name), {})
            if (old.get('source_sha256') != row['source_sha256']
                    or not old or candidate_sha(old) != row['signed_previous_sha256']):
                continue
            markers = obs.get('markers', {}).get(name, [])
            if (len(markers) != 3 or {m.get('account') for m in markers} != {'malin','axel','alma'}
                    or any(m.get('owner') != 'yeager' or type(m.get('reviewed_by_you')) is not bool
                           or type(m.get('review_count')) is not int
                           or not 0 <= m['review_count'] <= 3
                           or not 0 < m.get('observed_at', 0) <= time.time() for m in markers)
                    or len({m['review_count'] for m in markers}) != 1
                    or sum(m['reviewed_by_you'] for m in markers) > markers[0]['review_count']):
                continue
            yield row, markers


def observed_reviews(root):
    for row, markers in observations(root):
        for marker in markers:
            if marker['reviewed_by_you']:
                yield dict(package=row['package'], source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row), account=marker['account'], owner='yeager',
                    status='reviewed', timestamp=marker['observed_at'],
                    verified_existing_review=True, observed_review_count=marker['review_count'])
