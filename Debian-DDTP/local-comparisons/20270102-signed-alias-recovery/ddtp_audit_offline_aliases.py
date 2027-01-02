#!/usr/bin/env python3
"""Audit additional exact-source alias drafts without changing queues."""
import csv
import json
import sqlite3
import time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_fallback import references, signed_rows
from ddtp_offline_alias_candidates import candidates
from ddtp_offline_ubuntu_candidates import candidates as ubuntu


def main():
    verify_indexes()
    root = Path(__file__).resolve().parent
    refs = references(root)
    excluded = {m for m, _, _ in descriptions(INDEX/'Translation-sv.bz2')}
    excluded.update(r['description_md5'] for r in signed_rows(root, refs))
    excluded.update(r['description_md5'] for r in ubuntu())
    with sqlite3.connect(f'file:{root}/.ddtp-offline-review/queue.sqlite3?mode=ro', uri=True) as db:
        excluded.update(r[0] for r in db.execute("SELECT json_extract(item,'$.description_md5') FROM jobs"))
    with (root/'.ddtp-current-popcon.tsv').open() as stream:
        ranks = [(r['paket'], int(r['popcon_rank']), r['beskrivnings_md5'])
                 for r in csv.DictReader(stream, delimiter='\t')]
    rows = list(candidates(refs, (r for filename in ('Translation-en.xz','Translation-contrib-en.xz')
                                  for r in descriptions(INDEX/filename)), ranks, excluded))
    import hashlib
    print(json.dumps(dict(release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
        checked_at=time.time(), count=len(rows), scope='Unreviewed exact-source alias drafts; no submission or approval',
        candidates=[{k:r[k] for k in ('package','popcon_rank','description_md5','source_sha256',
                                       'draft_origin_package')} for r in rows]), indent=2))


if __name__ == '__main__':
    main()
