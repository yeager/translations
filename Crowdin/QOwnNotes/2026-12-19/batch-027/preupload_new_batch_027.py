import json, time, urllib.request, urllib.error, secretstorage
from pathlib import Path

D = Path(__file__).parent
PID = 158883
BASE = 'https://api.crowdin.com/api/v2'
token = next(secretstorage.search_items(secretstorage.dbus_init(), {'service': 'crowdin'})).get_secret().decode()

def req(path, method='GET', body=None):
    data = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
    headers = {'Authorization': 'Bearer ' + token, 'Accept': 'application/json', 'Content-Type': 'application/json'}
    for n in range(7):
        request = urllib.request.Request(BASE + path, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                raw = response.read()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as error:
            if error.code == 429 or 500 <= error.code < 600:
                time.sleep(max(2 ** n, int(error.headers.get('Retry-After', '2'))))
                continue
            raise RuntimeError(f'{error.code} {path}: {error.read().decode()[:800]}')
    raise RuntimeError('retry limit ' + path)

def page(path):
    out, offset = [], 0
    while True:
        result = req(path + ('&' if '?' in path else '?') + f'limit=500&offset={offset}')
        rows = [item.get('data', item) for item in result.get('data', [])]
        out.extend(rows)
        if len(rows) < 500:
            return out
        offset += 500

review = json.loads((D / 'new-batch-027-review.json').read_text())
items = json.loads((D / 'new-batch-027-proposed.json').read_text())
expected = {str(row['stringId']): row for row in review}
file = req(f'/projects/{PID}/files/1')['data']
if file.get('status') != 'active' or file.get('workflowId') is not None:
    raise SystemExit('component status/workflow changed')
source = page(f'/projects/{PID}/strings?fileId=1')
source_by_id = {str(row['id']): row for row in source}
for sid, row in expected.items():
    live = source_by_id.get(sid)
    if not live or live.get('text') != row.get('source'):
        raise SystemExit('source changed or missing for string ' + sid)

ids = sorted(expected)
current = []
for start in range(0, len(ids), 100):
    current.extend(page(f'/projects/{PID}/languages/sv-SE/translations?stringIds={",".join(ids[start:start+100])}'))
if current:
    raise SystemExit(f'{len(current)} translations appeared before upload')

qa = req(f'/projects/{PID}/translations/validate-qa-checks', 'POST', items)
now = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
report = {
    'checkedAt': now,
    'file': {key: file.get(key) for key in ('id', 'name', 'path', 'status', 'workflowId')},
    'sourceStringCount': len(source),
    'proposedStringCount': len(review),
    'proposedTranslationForms': len(items),
    'currentTranslationsForProposals': len(current),
    'qa': qa,
}
(D / 'crowdin-qa-preupload-new-batch-027.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: report[key] for key in ('checkedAt', 'file', 'sourceStringCount', 'proposedStringCount', 'proposedTranslationForms', 'currentTranslationsForProposals')}, ensure_ascii=False))
print(json.dumps({'qa': qa}, ensure_ascii=False))
