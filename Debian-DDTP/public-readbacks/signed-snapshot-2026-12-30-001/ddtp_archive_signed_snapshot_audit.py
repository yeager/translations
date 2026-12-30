#!/usr/bin/env python3
"""Bind public readbacks to the currently verified signed Forky snapshot."""
import hashlib
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, verify_indexes

ROOT = Path(__file__).resolve().parent


def main():
    verify_indexes()
    release = (INDEX / 'InRelease').read_bytes()
    signed = json.loads((ROOT / 'DDTP-signed-exact-publication.json').read_text())
    release_sha = hashlib.sha256(release).hexdigest()
    if signed['release_sha256'] != release_sha:
        raise ValueError('Signed publication report refers to a different release')
    statuses = {(r['package'], r['source_sha256'], r['candidate_sha256']): r['status']
                for r in signed['rows']}
    readbacks = [json.loads(line) for line in
                 (ROOT / 'DDTP-public-readback-audit-001.jsonl').read_text().splitlines()]
    result = []
    for row in readbacks:
        key = tuple(row[k] for k in ('package', 'source_sha256', 'candidate_sha256'))
        result.append(dict(row, current_signed_status=statuses.get(key, 'missing'),
                           current_release_sha256=release_sha))
    report = dict(release_sha256=release_sha, signed_revision_counts=signed['counts'],
                  signed_revision_total=signed['total'], readbacks=result,
                  scope='Signed report covers saved revisions. Public readbacks have their own timestamps.')
    (ROOT / 'DDTP-signed-snapshot-audit-001.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('Signed snapshot:', release_sha, 'readbacks:', len(result))


if __name__ == '__main__':
    main()
