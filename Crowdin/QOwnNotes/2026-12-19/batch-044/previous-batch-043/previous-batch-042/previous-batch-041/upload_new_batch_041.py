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

review = json.loads((D / 'new-batch-041-review.json').read_text())
items = json.loads((D / 'new-batch-041-proposed.json').read_text())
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

(D / 'upload-receipts-new-batch-041.json').write_text('[]\n')
receipts = []
for index, item in enumerate(items, 1):
    data = req(f'/projects/{PID}/translations', 'POST', item).get('data', {})
    receipts.append({'stringId': item['stringId'], 'pluralCategoryName': item.get('pluralCategoryName', 'none'),
                     'translationId': data.get('id'), 'text': item['text']})
    (D / 'upload-receipts-new-batch-041.json').write_text(json.dumps(receipts, ensure_ascii=False, indent=2) + '\n')
    print(f"uploaded {index}/{len(items)}: {item['stringId']} {item.get('pluralCategoryName', 'none')}", flush=True)
    if index < len(items):
        time.sleep(2)

readback = []
for start in range(0, len(ids), 100):
    readback.extend(page(f'/projects/{PID}/languages/sv-SE/translations?stringIds={",".join(ids[start:start+100])}'))
by_id = {}
for translation in readback:
    by_id.setdefault(str(translation['stringId']), []).append(translation)
checks = []
for item in items:
    sid = str(item['stringId'])
    form = item.get('pluralCategoryName', 'none')
    records = by_id.get(sid, [])
    if form == 'none':
        found = [translation for translation in records if translation.get('text') == item['text']]
        actual = found[0].get('text') if len(found) == 1 else None
        translation_ids = [t.get('translationId', t.get('id')) for t in found]
    else:
        found = [plural for translation in records for plural in translation.get('plurals', [])
                 if plural.get('pluralForm') == form and plural.get('text') == item['text']]
        actual = found[0].get('text') if len(found) == 1 else None
        translation_ids = [t.get('translationId', t.get('id')) for t in found]
    checks.append({'stringId': sid, 'pluralCategoryName': form, 'expected': item['text'],
                   'actual': actual, 'verified': actual == item['text'] and len(translation_ids) == 1,
                   'translationIds': translation_ids})
if not all(check['verified'] for check in checks):
    report = {'checkedAt': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
              'expectedForms': len(items), 'verifiedForms': sum(c['verified'] for c in checks),
              'checks': checks, 'readback': readback}
    (D / 'readback-new-batch-041.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    raise SystemExit('exact server readback mismatch')

progress = page(f'/projects/{PID}/languages/sv-SE/progress')
file_progress = next(row for row in progress if row.get('fileId') == 1)
now = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
report = {'checkedAt': now, 'fileId': 1, 'fileName': file['name'],
          'expectedForms': len(items), 'verifiedForms': sum(c['verified'] for c in checks),
          'submittedStrings': len(review), 'readback': checks,
          'serverFileProgress': file_progress}
(D / 'readback-new-batch-041.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
(D / 'component-after-new-batch-041.json').write_text(json.dumps(
    {'checkedAt': now, 'file': file, 'fileProgress': file_progress,
     'submittedStrings': len(review), 'submittedForms': len(items),
     'verifiedForms': sum(c['verified'] for c in checks)}, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'submittedStrings': len(review), 'submittedForms': len(items),
                  'verifiedForms': sum(c['verified'] for c in checks),
                  'fileProgress': file_progress}, ensure_ascii=False), flush=True)
