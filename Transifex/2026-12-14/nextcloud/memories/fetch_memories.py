import json
import pathlib
import urllib.parse
import urllib.request

OUT = pathlib.Path(__file__).parent
TOKEN = next(line.split('=', 1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
RESOURCE = 'o:nextcloud:p:nextcloud:r:memories'
BASE = 'https://rest.api.transifex.com'
HEADERS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json'}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as response:
        return json.load(response)

resource = get(f'{BASE}/resources/{RESOURCE}')
query = urllib.parse.urlencode({'filter[resource]': RESOURCE, 'filter[language]': 'l:sv', 'include': 'resource_string'})
url = f'{BASE}/resource_translations?{query}'
rows = []
while url:
    page = get(url)
    included = {item['id']: item for item in page.get('included', []) if item.get('type') == 'resource_strings'}
    for item in page.get('data', []):
        attrs = item['attributes']
        sid = item.get('relationships', {}).get('resource_string', {}).get('data', {}).get('id')
        string = included.get(sid, {}).get('attributes', {})
        rows.append({
            'source_id': sid,
            'translation_id': item['id'],
            'key': string.get('key'),
            'context': string.get('context'),
            'source': string.get('strings') or {},
            'target': attrs.get('strings') or {},
            'occurrences': string.get('occurrences'),
            'developer_comment': string.get('developer_comment'),
            'instructions': string.get('instructions'),
            'tags': string.get('tags'),
            'reviewed': attrs.get('reviewed'),
            'proofread': attrs.get('proofread'),
        })
    url = page.get('links', {}).get('next')

snapshot = {'project': 'Nextcloud', 'resource': 'memories', 'date': '2026-12-14', 'resource_attributes': resource.get('data', {}).get('attributes', {}), 'row_count': len(rows), 'rows': rows}
(OUT / 'memories-live-fresh.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'resource_id': RESOURCE, 'slug': snapshot['resource_attributes'].get('slug'), 'name': snapshot['resource_attributes'].get('name'), 'rows': len(rows), 'empty_targets': sum(not any(row['target'].values()) for row in rows), 'reviewed': sum(bool(row['reviewed']) for row in rows), 'proofread': sum(bool(row['proofread']) for row in rows)}, ensure_ascii=False))
