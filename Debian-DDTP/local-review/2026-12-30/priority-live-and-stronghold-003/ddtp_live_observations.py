"""Read-only, hash-bound DDTSS observations for language audits."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha

def observed_revisions(root: Path, previous: dict, now=None):
    """Return observed owner text only when all local evidence still matches."""
    found = {}
    now = time.time() if now is None else now
    for proof_path in sorted(root.glob('DDTP-*-live-reconciled-*-evidence.json')):
        stem = proof_path.name.removesuffix('-evidence.json')
        batch = root / (stem + '.json')
        report = root / (stem + '-alla-granskningar.json')
        if not batch.exists() or not report.exists():
            continue
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
            continue
        checks = {r['package']: r for r in qa['rows']}
        proofs = {r['package']: r for r in json.loads(proof_path.read_text())}
        for row in json.loads(raw):
            name = row['package']
            old, proof, check = previous.get(name), proofs.get(name, {}), checks.get(name, {})
            owner_observed = (proof.get('method') == 'read_only_live_owner_page'
                              and proof.get('owner_observed') == 'yeager'
                              and proof.get('publication_verified') is False)
            public_observed = (proof.get('method') == 'read_only_public_page'
                               and proof.get('publication_verified') is True
                               and proof.get('source_current_verified') is True
                               and isinstance(proof.get('description_id'), int)
                               and proof['description_id'] > 0)
            if (not old or not (owner_observed or public_observed)
                or not isinstance(proof.get('checked_at'), (int, float))
                or not 0 <= now - proof['checked_at'] < 86400
                or proof.get('submitted_by_this_check') is not False
                or proof.get('previous_local_sha256') != candidate_sha(old)
                or proof.get('source_sha256') != old.get('source_sha256')
                or sha(row['original_short'], row['original_long']) != old.get('source_sha256')
                or proof.get('candidate_sha256') != candidate_sha(row)
                or not check.get('all_five_reports_current') or check.get('lint_errors')
                or check.get('source_sha256') != old.get('source_sha256')
                or check.get('candidate_sha256') != candidate_sha(row)):
                continue
            if name not in found or proof.get('checked_at', 0) > found[name][1].get('checked_at', 0):
                found[name] = (row, proof)
    return found
