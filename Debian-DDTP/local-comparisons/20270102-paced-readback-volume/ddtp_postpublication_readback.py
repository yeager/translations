#!/usr/bin/env python3
"""Paced read-only verification of signed, ordered-review DDTP revisions."""
import hashlib
import fcntl
import json
import os
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_queue_review_corrected import public_exact
from ddtp_build_debian_fallback import INDEX, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
LOG = ROOT/'DDTP-postpublication-readbacks-001.jsonl'

def readback_limit():
    limit = int(os.environ.get('DDTP_PUBLIC_READBACK_LIMIT', '10'))
    if not 1 <= limit <= 30:
        raise ValueError('Public readback limit must be between 1 and 30')
    return limit

def main():
    limit = readback_limit()
    verify_indexes()
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    signed = json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
    if signed['release_sha256'] != release:
        raise ValueError('Refresh signed publication evidence first')
    audit = json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
    ordered = {tuple(k) for k in audit['verified_keys']}
    records, items = current_submitted_index(ROOT)
    done = set()
    deferred_until = {}
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            r = json.loads(line)
            if r.get('status') == 'exact_public':
                done.add((r['package'],r['source_sha256'],r['candidate_sha256'],r['release_sha256']))
            elif r.get('status') == 'public_not_exact':
                key = (r['package'],r['source_sha256'],r['candidate_sha256'],r['release_sha256'])
                deferred_until[key] = r.get('checked_at', 0) + 86400
    selected = []
    for r in signed['rows']:
        name = r['package']
        key = (name,r['source_sha256'],r['candidate_sha256'])
        item, receipt = items.get(name), records.get(name)
        if (r['status'] != 'signed_exact' or key not in ordered or not item or not receipt
            or not receipt.get('description_id') or key+(release,) in done
            or deferred_until.get(key+(release,), 0) > time.time()):
            continue
        if (sha(item['original_short'],item['original_long']) != key[1]
            or candidate_sha(item) != key[2]
            or requires_scope_review(item['original_short'],item['original_long'])
            or RISK.search(item['original_short']+' '+item['original_long'])):
            continue
        selected.append((key,item,receipt,r))
    selected.sort(key=lambda v:(v[1].get('popcon_rank') or 2**31,v[0][0]))
    for key,item,receipt,r in selected[:limit]:
        time.sleep(10)
        desc = int(receipt['description_id'])
        try:
            matched = public_exact(key[0],item['original_short'],item['original_long'],
                item['candidate_short'],item['candidate_long'],description_ids=[desc])
            status = 'exact_public' if matched == desc else 'public_not_exact'
        except (OSError,ValueError) as exc:
            status = 'read_deferred'
        record = dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
            description_id=desc,release_sha256=release,description_md5=r['description_md5'],
            checked_at=time.time(),status=status,
            url=f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv')
        with LOG.open('a') as f:
            f.write(json.dumps(record,ensure_ascii=False)+'\n')
        print(key[0],status,flush=True)
        if status == 'read_deferred':
            break  # Avoid repeated requests while the server is unavailable.

if __name__ == '__main__':
    with (ROOT/'.ddtp-postpublication-readback.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(0)
        main()
