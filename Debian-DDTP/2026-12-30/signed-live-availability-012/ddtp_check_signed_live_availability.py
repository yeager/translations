#!/usr/bin/env python3
"""Check whether signed correction sources still exist on the live DDTP site."""
import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT/'DDTP-signed-live-availability.json'

def inspect(name):
    query = urllib.parse.urlencode({'package':name})
    with urllib.request.urlopen('https://ddtp.debian.org/ddt.cgi?'+query, timeout=30) as response:
        body = response.read().decode('utf-8','replace')
        status = response.status
    title = re.search(r'<title>(.*?)</title>',body,re.I|re.S)
    if status != 200 or not title or 'package: '+name not in html.unescape(title.group(1)):
        raise ValueError(name+': unexpected DDTP response')
    return list(dict.fromkeys(re.findall(r'ddt\.cgi\?desc_id=(\d+)',body)))

def main():
    rows = json.loads((ROOT/'DDTP-signed-qa-fixes-012.json').read_text())
    output = []
    for row in rows:
        time.sleep(10)
        ids = inspect(row['package'])
        output.append(dict(package=row['package'],source_sha256=row['source_sha256'],
            signed_previous_sha256=row['signed_previous_sha256'],
            candidate_sha256=candidate_sha(row),release_sha256=row['release_sha256'],
            description_ids=ids,state='no_live_description_ids' if not ids else 'requires_source_check',
            checked_at=time.time(),read_only=True))
        write_json(OUTPUT,output)
        print(row['package'],output[-1]['state'],flush=True)

if __name__ == '__main__':
    main()
