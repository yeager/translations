"""Revalidate a reviewed signed draft after an archive release rolls over."""
import hashlib
import json
import re
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha, sha


def pinned_predecessor(row, root, current_pairs):
    """Require the pinned inventory and today's signed predecessor to agree."""
    release = row.get('release_sha256', '')
    inventory = row.get('signed_inventory', '')
    if not re.fullmatch(r'[0-9a-f]{64}', release) or not re.fullmatch(
            r'DDTP-signed-qa-inventory-\d{3}\.json', inventory):
        raise ValueError('Invalid signed inventory identity')
    raw = (Path(root) / '.ddtp-signed-qa' / release / inventory).read_bytes()
    if hashlib.sha256(raw).hexdigest() != row.get('signed_inventory_sha256'):
        raise ValueError('Signed inventory checksum changed')
    matches = [r for r in json.loads(raw) if r.get('package') == row['package']
               and r.get('description_md5') == row['description_md5']]
    if len(matches) != 1:
        raise ValueError('Signed inventory entry missing or ambiguous')
    old = matches[0]
    current = current_pairs.get(row['description_md5'])
    source = row['source_sha256']
    if (not current or old.get('release_sha256') != release
        or current.get('package') != row['package']
        or old.get('source_sha256') != source or current.get('source_sha256') != source
        or sha(old['original_short'], old['original_long']) != source
        or sha(current['original_short'], current['original_long']) != source
        or sha(row['original_short'], row['original_long']) != source
        or candidate_sha(old) != row.get('signed_previous_sha256')
        or candidate_sha(current) != row.get('signed_previous_sha256')):
        raise ValueError('Current signed source or predecessor changed')
    return old


def verify_reviewed_batch(batch, row, current_pairs, linter_revision, root):
    """Validate all historical review evidence against an unchanged current pair."""
    from ddtp_verify_offline_signed import verify
    old = pinned_predecessor(row, root, current_pairs)
    verified = verify(batch.parent, {row['description_md5']: old},
                      row['release_sha256'], linter_revision, batch.stem[-3:])
    if verified != row:
        raise ValueError('Signed row differs from reviewed draft')
    return current_pairs[row['description_md5']]
