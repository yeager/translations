#!/usr/bin/env python3
"""Read the current public Swedish descriptions for priority source comparisons."""
import json
import time
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha

ROOT=Path(__file__).resolve().parent
NAMES=('libcap2','libzstd1','libsqlite3-0','liblzma5')

def main():
    records=[json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    result=[]
    for name in NAMES:
        row=next(r['item'] for r in reversed(records) if r['package']==name and 'item' in r)
        desc,published=verify_description(dict(row,description_id=None),delay=10,with_publication=True)
        time.sleep(10)
        _,short,long=public_description(name,desc)
        result.append(dict(package=name,description_id=desc,source_sha256=row['source_sha256'],
            original_short=row['original_short'],original_long=row['original_long'],
            published=published,public_short=short,public_long=long,
            public_sha256=sha(short,long) if short is not None and long is not None else None,
            checked_at=time.time(),read_only=True))
        write_json(ROOT/'DDTP-priority-public-audit-712.json',result)
        print(name,'published' if published else 'not_published',flush=True)

if __name__=='__main__': main()
