#!/usr/bin/env python3
"""Read-only, paced public DDTP audit of current Popcon leaders."""
import csv, html, json, re, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = 'https://ddtp.debian.org/ddt.cgi?'

def main():
    with (ROOT / '.ddtp-current-popcon.tsv').open() as f:
        leaders = list(csv.DictReader(f, delimiter='\t'))[:3]
    rows = []
    last = 0.0
    def read(query):
        nonlocal last
        time.sleep(max(0, 10 - (time.monotonic() - last)))
        try:
            with urllib.request.urlopen(BASE + query, timeout=30) as r:
                return r.read().decode('utf-8', 'replace')
        finally:
            last = time.monotonic()
    for entry in leaders:
        package = entry['paket']
        if not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*', package):
            raise ValueError('Invalid package')
        listing = read('package=' + urllib.parse.quote(package) + '&language=sv')
        active = re.search(r'desc_id=(\d+)[^\n]*?Description', '')  # IDs are listed as links
        # Match the first description link whose following block says active.
        matches = list(re.finditer(r'ddt\.cgi\?desc_id=(\d+)', listing))
        desc = None
        for i, match in enumerate(matches):
            block = listing[match.end():matches[i+1].start() if i+1 < len(matches) else len(listing)]
            if 'This Description is active' in html.unescape(re.sub(r'<[^>]+>', ' ', block)):
                desc = match.group(1)
                break
        if not desc:
            rows.append(dict(package=package, rank=entry['popcon_rank'], status='active_id_unresolved'))
            continue
        page = read('desc_id=' + desc + '&language=sv')
        pre = re.search(r'<pre>\s*Description-sv: ([^\n<]*)(.*?)</pre>', page, re.S)
        parts = re.findall(r'([a-f0-9]{32})\s+(not translated|translated)', html.unescape(re.sub(r'<[^>]+>', ' ', page)))
        rows.append(dict(package=package, rank=entry['popcon_rank'], description_id=int(desc),
                         url=BASE+'desc_id='+desc+'&language=sv',
                         swedish_visible=bool(pre and (html.unescape(pre.group(1)).strip() or
                             html.unescape(pre.group(2)).strip(' .\n\t'))),
                         component_status=[s for _,s in parts],
                         status='public_observation_only'))
    result=dict(checked_at=datetime.now(timezone.utc).isoformat(), scope='top three current Popcon entries', rows=rows)
    out=ROOT/'DDTP-popcon-leaders-public-audit-003.json'
    with out.open('x') as f: json.dump(result,f,ensure_ascii=False,indent=2); f.write('\n')
    print(json.dumps(result,ensure_ascii=False))
if __name__ == '__main__': main()
