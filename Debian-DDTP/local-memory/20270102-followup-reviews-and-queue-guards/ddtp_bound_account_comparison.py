"""Reuse an exact, independently reviewed signed draft after live text comparison.

The caller must first read the live owner, English and Swedish text. This
produces local comparison evidence, never an account review receipt.
"""
import hashlib
import json
import time
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha


def signed_review_pass(root, item, account):
    if account != 'malin' or not item.get('signed_previous_sha256'):
        return None
    identity = (item['package'], item['source_sha256'], candidate_sha(item))
    for path in sorted(root.glob('malin-independent-signed-???.json'), reverse=True):
        serial = path.stem[-3:]
        if not serial.isdigit() or int(serial) < 580:
            continue
        proof = json.loads(path.read_text())
        if (proof.get('reviewer') != 'separate-agent-malin-role'
            or proof.get('scope') != 'local only; no DDTSS action'
            or proof.get('signed_source_verified') is not True):
            continue
        findings = [r for r in proof.get('rows', []) if
                    (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')) == identity
                    and r.get('verdict') == 'equivalent' and r.get('note')]
        if len(findings) != 1:
            continue
        from ddtp_verify_offline_signed import verify
        from ddtp_signed_published_sources import signed_pairs
        from ddtp_build_debian_fallback import INDEX
        from ddtp_promote_signed_staging import current_revision
        digest = lambda raw: hashlib.sha256(raw).hexdigest()
        try:
            verified = verify(root, signed_pairs(), digest((INDEX / 'InRelease').read_bytes()),
                              current_revision(), serial)
        except (OSError, ValueError, KeyError, TypeError, StopIteration):
            continue
        if (verified.get('package') != identity[0] or verified.get('source_sha256') != identity[1]
            or candidate_sha(verified) != identity[2]
            or verified.get('description_md5') != item.get('description_md5')
            or verified.get('original_short') != item.get('original_short')
            or verified.get('original_long') != item.get('original_long')):
            continue
        return dict(account=account, package=identity[0], source_sha256=identity[1],
                    candidate_sha256=identity[2], method='assistant_separate_source_comparison',
                    compared_at=time.time(), review_report=path.name,
                    review_sha256=digest(path.read_bytes()),
                    note='Separat källbunden Malin-granskning verifierad mot exakt live-text. '
                         'Detta är ett lokalt jämförelsebevis.')
    return None
