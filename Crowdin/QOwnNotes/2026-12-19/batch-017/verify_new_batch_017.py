import json, time, urllib.request, secretstorage
from pathlib import Path

D = Path(__file__).parent
PID = 158883
BASE = 'https://api.crowdin.com/api/v2'
token = next(secretstorage.search_items(secretstorage.dbus_init(), {'service': 'crowdin'})).get_secret().decode()

def req(path):
    request = urllib.request.Request(BASE + path, headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/json'})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)

def page(path):
    out, offset = [], 0
    while True:
        result = req(path + ('&' if '?' in path else '?') + f'limit=500&offset={offset}')
        rows = [item.get('data', item) for item in result.get('data', [])]
        out.extend(rows)
        if len(rows) < 500:
            return out
        offset += 500

items = json.loads((D / 'new-batch-017-proposed.json').read_text())
ids = sorted({str(item['stringId']) for item in items})
live = []
for start in range(0, len(ids), 100):
    live.extend(page(f'/projects/{PID}/languages/sv-SE/translations?stringIds={",".join(ids[start:start+100])}'))
by_id = {str(row['stringId']): row for row in live}
checks = []
for item in items:
    sid = str(item['stringId'])
    record = by_id.get(sid)
    category = item.get('pluralCategoryName', 'none')
    if category == 'none':
        actual = record.get('text') if record else None
        exact_record_count = 1 if actual == item['text'] else 0
    else:
        forms = [plural for plural in (record or {}).get('plurals', []) if plural.get('pluralForm') == category]
        actual = forms[0].get('text') if len(forms) == 1 else None
        exact_record_count = len(forms) if actual == item['text'] else 0
    checks.append({'stringId': sid, 'pluralCategoryName': category,
                   'expected': item['text'], 'actual': actual,
                   'verified': actual == item['text'] and exact_record_count == 1})
if not all(check['verified'] for check in checks):
    raise SystemExit('Exact server readback failed')

progress = next(row for row in page(f'/projects/{PID}/languages/sv-SE/progress') if row.get('fileId') == 1)
now = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
report = {'checkedAt': now, 'fileId': 1, 'strings': len(ids), 'forms': len(items),
          'verifiedForms': sum(check['verified'] for check in checks),
          'exactReadback': True, 'groupedPluralReadbackHandled': True,
          'checks': checks, 'serverProgress': progress}
(D / 'verified-readback-new-batch-017.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
(D / 'component-after-new-batch-017.json').write_text(json.dumps(
    {'checkedAt': now, 'fileId': 1, 'fileName': 'QOwnNotes_en.ts',
     'fileProgress': progress, 'submittedStrings': len(ids),
     'submittedForms': len(items), 'verifiedForms': sum(c['verified'] for c in checks)},
    ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'checkedAt': now, 'strings': len(ids), 'forms': len(items),
                  'verifiedForms': sum(c['verified'] for c in checks),
                  'serverProgress': progress}, ensure_ascii=False))
