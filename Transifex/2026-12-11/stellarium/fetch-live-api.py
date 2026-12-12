#!/usr/bin/env python3
"""Fetch every current Swedish Stellarium translation and resource statistic from Transifex."""
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent
TOKEN_FILE = Path.home() / '.config/l10n/transifex.env'
TOKEN = next(line.split('=', 1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE = 'https://rest.api.transifex.com'
HEADERS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json'}
RESOURCES = json.loads((ROOT / 'resources.json').read_text())

def get(session, url, params=None):
    for attempt in range(8):
        response = session.get(url, headers=HEADERS, params=params, timeout=90)
        if response.status_code == 429 or response.status_code >= 500:
            time.sleep(min(2 ** attempt, 30))
            continue
        response.raise_for_status()
        return response.json()
    raise RuntimeError(f'Transifex request repeatedly failed: {url.split("?")[0]}')

def fetch_resource(resource):
    session = requests.Session()
    params = {'filter[resource]': resource['id'], 'filter[language]': 'l:sv', 'include': 'resource_string'}
    url = BASE + '/resource_translations'
    rows = []
    while url:
        data = get(session, url, params)
        params = None
        strings = {obj['id']: obj for obj in data.get('included', [])}
        for item in data['data']:
            attr = item['attributes']
            srid = item['relationships']['resource_string']['data']['id']
            source = strings[srid]['attributes']
            rows.append({
                'resource_id': resource['id'],
                'resource': resource['name'],
                'source_id': srid,
                'translation_id': item['id'],
                'key': source.get('key') or '',
                'context': source.get('context') or '',
                'source_forms': source.get('strings') or {},
                'target_forms': attr.get('strings') or {},
                'reviewed': attr.get('reviewed'),
                'translated': bool(attr.get('strings')),
            })
        url = data.get('links', {}).get('next')
    stat = get(session, BASE + '/resource_language_stats/' + resource['id'] + ':l:sv')['data']
    return rows, stat

all_rows, all_stats = [], []
with ThreadPoolExecutor(max_workers=5) as pool:
    futures = {pool.submit(fetch_resource, r): r for r in RESOURCES}
    for future in as_completed(futures):
        rows, stats = future.result()
        all_rows.extend(rows)
        # A single resource_language_stats lookup returns one JSON:API object,
        # not a list. Extend() would silently append its field names instead.
        all_stats.append(stats)
all_rows.sort(key=lambda r: (r['resource'], r['translation_id']))
ids = [r['translation_id'] for r in all_rows]
if len(ids) != len(set(ids)):
    raise RuntimeError('Duplicate translation IDs in API snapshot')
if len({r['resource_id'] for r in all_rows}) != len(RESOURCES):
    raise RuntimeError('At least one project resource returned no strings')
if len(all_stats) != len(RESOURCES) or any(not isinstance(s, dict) or 'attributes' not in s for s in all_stats):
    raise RuntimeError('Resource statistics response is malformed')
for name, data in [('live-rows.json', all_rows), ('stats-live-current.json', all_stats)]:
    tmp = ROOT / (name + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(ROOT / name)
print(f'Fetched {len(all_rows):,} current translations across {len(RESOURCES)} resources; reviewed={sum(r["reviewed"] is True for r in all_rows):,}, unreviewed={sum(r["reviewed"] is False for r in all_rows):,}.')
