import json
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[5]
env = Path.home() / '.config/l10n/transifex.env'
token = next(line.split('=', 1)[1] for line in env.read_text().splitlines()
             if line.startswith('TRANSIFEX_TOKEN='))
s = requests.Session()
s.headers.update({'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.api+json'})
resource = 'o:lmms:p:lmms:r:lmms'
rows = []
for endpoint, params in (
    ('resource_translations', {'filter[resource]': resource, 'filter[language]': 'l:sv', 'include': 'resource_string'}),
):
    url = f'https://rest.api.transifex.com/{endpoint}'
    while url:
        response = s.get(url, params=params, timeout=90)
        response.raise_for_status()
        page = response.json()
        included = {x['id'].split(':s:')[-1]: x['attributes'] for x in page.get('included', []) if x['type'] == 'resource_strings'}
        for item in page['data']:
            attrs = item['attributes']
            rid = item['id'].rsplit(':l:', 1)[0].split(':s:')[-1]
            source = (included.get(rid, {}).get('strings') or {}).get('other')
            if source is None:
                continue
            rows.append({'id': item['id'], 'key': included[rid].get('key'), 'context': included[rid].get('context'),
                         'source': source, 'translation': (attrs.get('strings') or {}).get('other'),
                         'reviewed': attrs.get('reviewed'), 'proofread': attrs.get('proofread')})
        url = page.get('links', {}).get('next')
        params = None
for i, row in enumerate(rows, 1):
    row['order'] = i
out = Path(__file__).with_name('resource-translations-live.json')
out.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
print('fetched', len(rows), 'rows')
