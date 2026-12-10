import gzip, json, time
from pathlib import Path
import requests

D = Path(__file__).parent
TOKEN = next(line.split('=', 1)[1].strip() for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
S = requests.Session(); S.headers.update({'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json'})
BASE = 'https://rest.api.transifex.com'
def getall(path, params):
    url = f'{BASE}/{path}'; out = []
    while url:
        for attempt in range(6):
            response = S.get(url, params=params, timeout=90)
            if response.status_code not in (429, 500, 502, 503, 504): response.raise_for_status(); break
            time.sleep(min(2 ** attempt, 20))
        page = response.json(); out.extend(page['data']); url = page.get('links', {}).get('next'); params = None
    return out

project = 'o:opencloud-eu:p:opencloud-eu'
resources = getall('resources', {'filter[project]': project})
rows = []
for resource in resources:
    rid = resource['id']
    sources = getall('resource_strings', {'filter[resource]': rid})
    translations = getall('resource_translations', {'filter[resource]': rid, 'filter[language]': 'l:sv', 'include': 'resource_string'})
    source_by_id = {x['id']: x for x in sources}
    for t in translations:
        sid = t.get('relationships', {}).get('resource_string', {}).get('data', {}).get('id')
        src = source_by_id.get(sid)
        if src is None: raise ValueError(f'Missing source {sid}')
        sa = src['attributes']; ta = t['attributes']
        source_forms = sa.get('strings') or {}
        target_forms = ta.get('strings') or {}
        rows.append({
            'translation_id': t['id'], 'string_id': sid, 'resource_id': rid,
            'resource': resource['attributes'].get('name'), 'key': sa.get('key'),
            'source_forms': source_forms, 'target_forms': target_forms,
            'source': source_forms.get('other') or next(iter(source_forms.values()), ''),
            'target': target_forms.get('other') or '',
            'context': sa.get('developer_comment') or sa.get('context') or '',
            'occurrences': sa.get('occurrences'), 'pluralized': sa.get('pluralized', False),
            'reviewed': ta.get('reviewed', False), 'proofread': ta.get('proofread', False),
            'fuzzy': ta.get('fuzzy', False)
        })
D.joinpath('resources.json').write_text(json.dumps(resources, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
with gzip.open(D / 'live-rows.json.gz', 'wt', encoding='utf-8') as f: json.dump(rows, f, ensure_ascii=False, separators=(',', ':'))
missing = [r for r in rows if any(not (r['target_forms'].get(k) or '').strip() for k in r['source_forms'])]
D.joinpath('live-missing.json').write_text(json.dumps(missing, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'project': project, 'resources': len(resources), 'translations': len(rows), 'empty_strings': len(missing),
                  'pluralized_total': sum(bool(r['pluralized']) for r in rows),
                  'pluralized_missing': sum(bool(r['pluralized']) for r in missing),
                  'reviewed': sum(bool(r['reviewed']) for r in rows)}, ensure_ascii=False))
