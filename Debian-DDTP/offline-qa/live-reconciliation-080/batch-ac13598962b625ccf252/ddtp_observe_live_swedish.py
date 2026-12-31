#!/usr/bin/env python3
"""Read-only, paced comparison of cached DDTP IDs with local Swedish drafts."""
import argparse
import html
import json
import re
import sqlite3
import time
import urllib.request
from pathlib import Path
from ddtp_send_parallel import source_form_matches
from ddtp_verify_signed_publications import text_key

ROOT = Path(__file__).resolve().parent
SPOOL = ROOT/'.ddtp-offline-review'


def parse_page(body, package, description_id, item):
    title = re.search(r'<title>(.*?)</title>', body, re.I | re.S)
    if not title or not re.search(
            rf'package:\s*{re.escape(package)}\s*-\s*desc_id:\s*{description_id}\s*-\s*language:\s*sv',
            html.unescape(title[1]), re.I):
        raise ValueError('Package or description ID differs')
    clean = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
    en = re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>', body, re.S | re.I)
    if not en or not source_form_matches(clean(en[1]), item['original_short']) or not source_form_matches(clean(en[2]), item['original_long']):
        return None
    sv = re.search(r'<pre>\s*Description-sv:[ \t]*([^\n]*)\n(.*?)\n</pre>', body, re.S | re.I)
    if not sv or not clean(sv[1]).strip() or not clean(sv[2]).strip():
        return dict(status='no_live_swedish')
    short, long = clean(sv[1]), clean(sv[2])
    exact = text_key(short,long) == text_key(item['candidate_short'],item['candidate_long'])
    return dict(status='live_exact' if exact else 'live_other_translation',
                live_short=short, live_long=long)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=3)
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error('limit must be 1–20')
    queue = sqlite3.connect(f'{(SPOOL/"queue.sqlite3").as_uri()}?mode=ro', uri=True)
    cache = sqlite3.connect(f'{(SPOOL/"live-lookups.sqlite3").as_uri()}?mode=ro', uri=True)
    rows = queue.execute("SELECT package,source,candidate,item FROM jobs WHERE status='needs_check' AND evidence LIKE '%signed_publication_audit%' ORDER BY CAST(rank AS INTEGER)").fetchall()
    results = []
    output = SPOOL/'live-swedish-observations.jsonl'
    previous = set()
    if output.exists():
        previous = {(r['package'],r['source_sha256'],r['candidate_sha256'])
                    for r in map(json.loads,output.read_text().splitlines())
                    if r['status'] in ('live_exact','live_other_translation','no_live_swedish')}
    for name,source,candidate,raw in rows:
        if len(results) >= args.limit:
            break
        if (name,source,candidate) in previous:
            continue
        found = cache.execute('SELECT ids FROM lookups WHERE package=? AND source=?',
                              (name,source)).fetchone()
        if not found:
            continue
        item=json.loads(raw)
        result=None
        for desc in json.loads(found[0])[:3]:
            if not str(desc).isdigit():
                continue
            time.sleep(8)
            url=f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv'
            try:
                with urllib.request.urlopen(url,timeout=30) as response:
                    body=response.read().decode('utf-8','replace')
                result=parse_page(body,name,desc,item)
            except (OSError,ValueError) as exc:
                result=dict(status='deferred',error=type(exc).__name__)
            if result is not None:
                result.update(description_id=desc)
                break
        if result is None:
            result=dict(status='source_not_found_in_checked_ids')
        result.update(package=name,source_sha256=source,candidate_sha256=candidate,
                      observed_at=time.time())
        with output.open('a',encoding='utf-8') as f:
            f.write(json.dumps(result,ensure_ascii=False)+'\n')
        results.append(result)
        print(name,result['status'],flush=True)
    queue.close()
    cache.close()


if __name__ == '__main__':
    main()
