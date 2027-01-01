#!/usr/bin/env python3
"""Capture current public Swedish text for a separately assessed semantic audit."""
import argparse
import html
import json
import re
import time
import urllib.request
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_queue_correct_worker import sha


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--batch', required=True, type=Path)
    p.add_argument('--package', required=True)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--note', required=True, help='Actual source comparison findings')
    args = p.parse_args()
    if args.output.exists() or not args.note.strip():
        p.error('Output must be new and comparison notes must be present')
    row = next(r for r in json.loads(args.batch.read_text()) if r['package'] == args.package)
    if sha(row['original_short'], row['original_long']) != row['source_sha256']:
        raise ValueError('Source hash differs')
    desc, published = verify_description(dict(row, description_id=None), delay=5, with_publication=True)
    if not published:
        raise ValueError('Description is not published')
    time.sleep(8)
    with urllib.request.urlopen(f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv', timeout=30) as f:
        body = f.read().decode()
    match = re.search(r'<pre>\s*Description-sv: ([^\n]*)\n(.*?)\n</pre>', body, re.S)
    if not match:
        raise ValueError('Public Swedish text missing')
    short, long = (html.unescape(re.sub(r'<[^>]+>', '', part)) for part in match.groups())
    result = dict(package=args.package, description_id=desc, original_short=row['original_short'],
        original_long=row['original_long'], source_sha256=row['source_sha256'],
        candidate_short=short, candidate_long=long, advisory_only=True, public_readback=True,
        review_note=args.note, checked_at=time.time())
    args.output.write_text(json.dumps([result], ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
