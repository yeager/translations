#!/usr/bin/env python3
"""Read exact Swedish parts for known live descriptions without writing DDTSS."""
import hashlib
import html
import json
import re
import sys
import time
import urllib.request
from ddtp_offline_review import ROOT, connect
from ddtp_offline_live_lookup import parse_description
from ddtp_queue_correct_worker import sha, candidate_sha

def fetch(url):
    time.sleep(8)
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read().decode('utf-8', 'replace')

def main():
    db = connect()
    results = []
    for name in sys.argv[1:]:
        row = db.execute("SELECT source,candidate,item,evidence FROM jobs WHERE package=? "
                         "AND status='manual_required' ORDER BY rank LIMIT 1", (name,)).fetchone()
        if not row:
            continue
        source, candidate, raw, evidence = row
        item, evidence = json.loads(raw), json.loads(evidence or '{}')
        desc = (evidence.get('existing_translation_check') or {}).get('description_id')
        if not desc or sha(item['original_short'], item['original_long']) != source or candidate_sha(item) != candidate:
            continue
        body = fetch('https://ddtp.debian.org/ddt.cgi?desc_id='+str(int(desc)))
        if parse_description(body, item) is not True:
            print(name, 'source or live Swedish link not confirmed', flush=True)
            continue
        english = [item['original_short']] + [p+'\n' for p in re.split(r'\n \.\n', item['original_long'].rstrip())]
        hashes = [hashlib.md5(p.encode()).hexdigest() for p in english]
        linked = set(re.findall(r'part_md5=([0-9a-f]{32})&(?:amp;)?language=sv', body))
        if not all(h in linked for h in hashes):
            print(name, 'incomplete Swedish parts', flush=True)
            continue
        parts = []
        for h in hashes:
            part = fetch('https://ddtp.debian.org/ddt.cgi?part_md5='+h+'&language=sv')
            match = re.search(r'<pre>\s*Part:\s*\n(.*?)</pre>', part, re.S)
            if not match:
                raise ValueError('Missing Swedish part '+h)
            parts.append(html.unescape(re.sub(r'<[^>]+>', '', match.group(1))).strip())
        results.append(dict(package=name, description_id=desc, source_sha256=source,
            candidate_sha256=candidate, source_parts_md5=hashes, live_swedish_parts=parts,
            candidate_short=item['candidate_short'], candidate_long=item['candidate_long'],
            original_short=item['original_short'], original_long=item['original_long'],
            checked_at=time.time(), independent_review=False, signed_publication_verified=False))
        print(name, 'read', len(parts), 'live Swedish parts', flush=True)
    if results:
        data = (json.dumps(results, ensure_ascii=False, indent=2)+'\n').encode()
        out = ROOT/('DDTP-live-part-reconciliation-'+hashlib.sha256(data).hexdigest()[:16]+'.json')
        out.write_bytes(data)
        print(out.name, flush=True)

if __name__ == '__main__':
    main()
