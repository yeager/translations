#!/usr/bin/env python3
"""Fetch all current Swedish Shattered Pixel Dungeon Transifex rows and stats."""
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
PROJECT = 'o:shattered-pixel:p:shattered-pixel-dungeon'

def get(session, url, params=None):
    for attempt in range(8):
        response = session.get(url, headers=HEADERS, params=params, timeout=90)
        if response.status_code == 429 or response.status_code >= 500:
            time.sleep(min(2 ** attempt, 30))
            continue
        response.raise_for_status()
        return response.json()
    raise RuntimeError(f'Transifex request repeatedly failed: {url.split("?")[0]}')

def pages(session, url, params=None):
    result = []
    while url:
        data = get(session, url, params)
        params = None
        result.extend(data.get('data', []))
        url = data.get('links', {}).get('next')
    return result

session = requests.Session()
resources = pages(session, BASE + '/resources', {'filter[project]': PROJECT})
if not resources:
    raise RuntimeError('No Transifex resources returned for project')
(ROOT / 'resources.json').write_text(json.dumps([
    {'id': r['id'], 'name': r['attributes']['name']} for r in resources
], ensure_ascii=False, indent=2) + '\n')

def fetch(resource):
    s = requests.Session()
    url = BASE + '/resource_translations'
    params = {'filter[resource]': resource['id'], 'filter[language]': 'l:sv', 'include': 'resource_string'}
    rows = []
    while url:
        data = get(s, url, params)
        params = None
        source_map = {obj['id']: obj['attributes'] for obj in data.get('included', [])}
        for item in data.get('data', []):
            a = item['attributes']
            source_id = item['relationships']['resource_string']['data']['id']
            source = source_map[source_id]
            rows.append({
                'resource_id': resource['id'],
                'resource': resource['attributes']['name'],
                'source_id': source_id,
                'translation_id': item['id'],
                'key': source.get('key') or '',
                'context': source.get('context') or '',
                'source_forms': source.get('strings') or {},
                'target_forms': a.get('strings') or {},
                'reviewed': a.get('reviewed'),
                'translated': bool(a.get('strings')),
            })
        url = data.get('links', {}).get('next')
    stats = get(s, BASE + '/resource_language_stats/' + resource['id'] + ':l:sv')['data']
    return rows, stats

all_rows, all_stats = [], []
with ThreadPoolExecutor(max_workers=5) as pool:
    futures = {pool.submit(fetch, r): r for r in resources}
    for future in as_completed(futures):
        rows, stats = future.result()
        all_rows.extend(rows)
        all_stats.append(stats)
all_rows.sort(key=lambda r: (r['resource'], r['translation_id']))
ids = [r['translation_id'] for r in all_rows]
if len(ids) != len(set(ids)):
    raise RuntimeError('Duplicate translation IDs in API snapshot')
if len({r['resource_id'] for r in all_rows}) != len(resources):
    raise RuntimeError('At least one resource returned no strings')
if len(all_stats) != len(resources) or any('attributes' not in s for s in all_stats):
    raise RuntimeError('Resource statistics response is malformed')
for name, data in [('live-rows-current.json', all_rows), ('stats-live-current.json', all_stats)]:
    tmp = ROOT / (name + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(ROOT / name)
print(f'Fetched {len(all_rows):,} current Swedish translations across {len(resources)} resources; reviewed={sum(r["reviewed"] is True for r in all_rows):,}, unreviewed={sum(r["reviewed"] is False for r in all_rows):,}, empty={sum(not r["translated"] for r in all_rows):,}.')
