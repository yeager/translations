import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).parent
TOKEN = next(line.split('=', 1)[1].strip().strip('"\'') for line in (Path.home() / '.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
RESOURCE = 'o:nextcloud:p:nextcloud:r:android-news'
BASE = 'https://rest.api.transifex.com'
HEADERS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json'}

def get(url):
    with urlopen(Request(url, headers=HEADERS), timeout=60) as response:
        return json.load(response)

resource = get(f'{BASE}/resources/{RESOURCE}')
query = urlencode({'filter[resource]': RESOURCE, 'filter[language]': 'l:sv', 'include': 'resource_string'})
url = f'{BASE}/resource_translations?{query}'
rows = []
while url:
    page = get(url)
    included = {item['id']: item for item in page.get('included', []) if item.get('type') == 'resource_strings'}
    for item in page.get('data', []):
        attrs = item['attributes']
        source_id = item.get('relationships', {}).get('resource_string', {}).get('data', {}).get('id')
        source = included.get(source_id, {}).get('attributes', {})
        rows.append({
            'source_id': source_id, 'translation_id': item['id'], 'key': source.get('key'),
            'context': source.get('context'), 'source': source.get('strings') or {},
            'target': attrs.get('strings') or {}, 'occurrences': source.get('occurrences'),
            'developer_comment': source.get('developer_comment'), 'instructions': source.get('instructions'),
            'tags': source.get('tags'), 'reviewed': attrs.get('reviewed'), 'proofread': attrs.get('proofread'),
        })
    url = page.get('links', {}).get('next')

snapshot = {'project': 'Nextcloud News for Android', 'resource': 'android-news', 'date': '2026-12-14', 'resource_attributes': resource.get('data', {}).get('attributes', {}), 'row_count': len(rows), 'rows': rows}
(HERE / 'android-news-live.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'resource_id': RESOURCE, 'rows': len(rows), 'empty_targets': sum(not any(row['target'].values()) for row in rows), 'reviewed': sum(bool(row['reviewed']) for row in rows), 'proofread': sum(bool(row['proofread']) for row in rows)}, ensure_ascii=False))
