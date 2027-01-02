"""Index exact observed owner revisions without claiming a new submission."""
import hashlib
import json
import re
from ddtp_queue_correct_worker import candidate_sha, sha


def validated_rows(raw, proof, audit_raw, qa, current):
    digest = lambda b: hashlib.sha256(b).hexdigest()
    if (proof.get('read_only') is not True or proof.get('batch_sha256') != digest(raw)
            or proof.get('audit_sha256') != digest(audit_raw)
            or qa.get('batch_sha256') != digest(raw)):
        return []
    audit = {r['package']: r for r in json.loads(audit_raw)}
    checks = {r['package']: r for r in qa['rows']}
    result = []
    for row in json.loads(raw):
        n = row['package']
        p, a, q = proof.get('packages', {}).get(n, {}), audit.get(n, {}), checks.get(n, {})
        s, c = row.get('source_sha256'), candidate_sha(row)
        if (p.get('owner') != 'yeager' or a.get('owner') != 'yeager'
                or not row.get('description_id') or p.get('description_id') != row['description_id']
                or row.get('description_md5') not in current.get(n, set())
                or p.get('public_description_md5') != row.get('description_md5')
                or not p.get('observed_at') or p['observed_at'] < a.get('observed_at', 0)
                or sha(row['original_short'], row['original_long']) != s
                or any(x.get('source_sha256') != s or x.get('candidate_sha256') != c
                       for x in (p, a, q))
                or not q.get('all_five_reports_current') or q.get('lint_errors')):
            continue
        result.append((row, dict(status='pending_verified', owner='yeager',
                                 description_id=row['description_id'], timestamp=p['observed_at'],
                                 source_sha256=s, candidate_sha256=c,
                                 verification='existing_owner_live_readback')))
    return result


def import_existing_queue(root, records, rows):
    from ddtp_current_description_index import package_index
    current = None
    for batch in sorted(root.glob('DDTP-queue-owner-observed-*.json')):
        match = re.fullmatch(r'DDTP-queue-owner-observed-([0-9]{3,})\.json', batch.name)
        if not match:
            continue
        proof = batch.with_name(batch.stem + '-readback.json')
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        audit = root / ('DDTP-existing-owner-audit-' + match.group(1) + '.json')
        if not all(p.exists() for p in (proof, report, audit)):
            continue
        if current is None:
            current = package_index()
        for row, receipt in validated_rows(batch.read_bytes(), json.loads(proof.read_text()),
                                          audit.read_bytes(), json.loads(report.read_text()), current):
            n = row['package']
            if receipt['timestamp'] > records.get(n, {}).get('timestamp', 0):
                records[n], rows[n] = receipt, row
