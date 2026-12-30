#!/usr/bin/env python3
"""Read exact public Swedish text for selected reviewed-source audits."""
import argparse
import fcntl
import html
import json
import re
import time
import urllib.request
from pathlib import Path

from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import verify_description

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packages', nargs='+')
    args = parser.parse_args()
    rows = json.loads((ROOT / 'DDTP-review-workbench-fallback-001.json').read_text())
    with (ROOT / '.ddtp-public-text-audit.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        for name in args.packages:
            row = next(r for r in rows if r['package'] == name)
            source = row['original_short'] + ' ' + row['original_long']
            if (requires_scope_review(row['original_short'], row['original_long'])
                    or RISK.search(source)
                    or sha(row['original_short'], row['original_long']) != row['source_sha256']):
                print(name, 'held', flush=True)
                continue
            try:
                desc, published = verify_description(dict(row, description_id=None),
                                                     delay=10, with_publication=True)
                if not published:
                    print(name, 'not published', flush=True)
                    continue
                time.sleep(10)
                with urllib.request.urlopen(
                        f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv',
                        timeout=30) as response:
                    body = response.read().decode('utf-8', 'replace')
                match = re.search(r'<pre>\s*Description-sv: ([^\n]*)\n(.*?)\n</pre>', body, re.S)
                if not match:
                    print(name, 'no public Swedish text', flush=True)
                    continue
                clean = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
                result = dict(package=name, description_id=desc, source_sha256=row['source_sha256'],
                              original_short=row['original_short'], original_long=row['original_long'],
                              public_short=clean(match.group(1)), public_long=clean(match.group(2)),
                              checked_at=time.time(), method='live_public_readback')
                with (ROOT / 'DDTP-live-public-text-audit.jsonl').open('a') as out:
                    out.write(json.dumps(result, ensure_ascii=False) + '\n')
                print(name, 'read back', flush=True)
            except (OSError, RuntimeError) as exc:
                print(name, 'deferred', str(exc)[:100], flush=True)
                break


if __name__ == '__main__':
    main()
