#!/usr/bin/env python3
"""Census exact signed-source fallback drafts against the local queue."""
import argparse
import collections
import hashlib
import json
import sqlite3
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, verify_indexes
from ddtp_offline_fallback import references, signed_rows
from ddtp_offline_review import ROOT, SPOOL


def audit():
    verify_indexes()
    refs=references(ROOT)
    rows=signed_rows(ROOT,refs)
    with sqlite3.connect((SPOOL/'queue.sqlite3').resolve().as_uri()+'?mode=ro',uri=True) as db:
        statuses=collections.defaultdict(set)
        for package,source,status in db.execute('SELECT package,source,status FROM jobs'):
            statuses[package,source].add(status)
    counts=collections.Counter()
    for row in rows:
        current=statuses.get((row['package'],row['source_sha256']))
        counts[','.join(sorted(current)) if current else 'not_in_local_queue']+=1
    return dict(release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
                reference_count=len(refs),current_signed_source_matches=len(rows),
                local_queue_status_counts=dict(counts),
                scope='Exact current signed English sources and local draft queue only. Drafts are not approvals or publication.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    data=audit()
    with args.output.open('x') as out:
        json.dump(data,out,ensure_ascii=False,indent=2)
        out.write('\n')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
