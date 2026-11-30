import json, os, time, urllib.error, urllib.request
from pathlib import Path
A = 'https://discourse.api.crowdin.com/api/v2'
T = os.environ['CROWDIN_TOKEN']
B = Path(__file__).parent

def req(path, method='GET', body=None):
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode()
    q = urllib.request.Request(A + path, data=data, method=method, headers={
        'Authorization': 'Bearer ' + T, 'Accept': 'application/json', 'Content-Type': 'application/json'})
    for i in range(7):
        try:
            with urllib.request.urlopen(q, timeout=60) as r:
                raw = r.read()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            if e.code == 429 or 500 <= e.code < 600:
                time.sleep(max(min(int(e.headers.get('Retry-After', '2')), 90), 2**i))
                continue
            raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
    raise RuntimeError('retry limit: ' + path)

def rows(path):
    out, off = [], 0
    while True:
        d = req(path + ('&' if '?' in path else '?') + f'limit=100&offset={off}')
        page = [x.get('data', x) for x in d.get('data', [])]
        out += page
        if len(page) < 100:
            return out
        off += 100

props = json.load(open(B / 'batch-115-proposed.json'))
snap = {x['id']: x for x in json.load(open(B / 'batch-115-current-source-and-translations.json'))}
approvals = rows('/projects/4/approvals?fileId=2371&languageId=sv')
(B / 'batch-115-pre-upload-approvals.json').write_text(json.dumps({'2371': approvals}, ensure_ascii=False, indent=2) + '\n')
receipts = []
for p in props:
    s = req(f"/projects/4/strings/{p['stringId']}")['data']
    if (s.get('branchId'), s.get('fileId'), s.get('text')) != (244, p['fileId'], p['source']):
        raise SystemExit('source changed ' + str(p['stringId']))
    ts = rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
    old = [(t.get('id'), t.get('text')) for t in snap[p['stringId']].get('translations', [])]
    now = [(t.get('id'), t.get('text')) for t in ts]
    hits = [t for t in ts if t.get('text') == p['text']]
    if hits:
        item = hits[0]
    else:
        if old != now or ts:
            raise SystemExit('translation changed since review ' + str(p['stringId']))
        item = req('/projects/4/translations', 'POST', {
            'stringId': p['stringId'], 'languageId': 'sv', 'text': p['text']}).get('data', {})
    if not item.get('id') or item.get('text') != p['text']:
        raise SystemExit('bad upload response ' + str(p['stringId']))
    receipts.append({'stringId': p['stringId'], 'translationId': item['id'], 'text': item['text']})
    (B / 'batch-115-upload-receipts.json').write_text(json.dumps(receipts, ensure_ascii=False, indent=2) + '\n')
    print('submitted/retained', p['stringId'], item['id'], flush=True)
    time.sleep(.45)
verified = []
for p in props:
    ts = rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
    hits = [t for t in ts if t.get('text') == p['text']]
    if len(hits) != 1:
        raise SystemExit('readback mismatch ' + str(p['stringId']))
    verified.append({'stringId': p['stringId'], 'translationId': hits[0]['id'], 'text': hits[0]['text'], 'verified': True})
    time.sleep(.12)
(B / 'batch-115-post-upload-verification.json').write_text(json.dumps(verified, ensure_ascii=False, indent=2) + '\n')
after = rows('/projects/4/approvals?fileId=2371&languageId=sv')
(B / 'batch-115-post-upload-approvals.json').write_text(json.dumps({'2371': after}, ensure_ascii=False, indent=2) + '\n')
if {x['id'] for x in approvals} != {x['id'] for x in after}:
    raise SystemExit('approval set changed')
progress = [x for x in rows('/projects/4/branches/244/languages/progress') if x.get('languageId') == 'sv']
(B / 'batch-115-progress-after-upload.json').write_text(json.dumps(progress, ensure_ascii=False, indent=2) + '\n')
qa = rows('/projects/4/qa-checks?languageIds=sv&fileId=2371')
ids = {p['stringId'] for p in props}
batch_qa = [x for x in qa if x.get('stringId') in ids]
(B / 'batch-115-post-upload-qa.json').write_text(json.dumps(batch_qa, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'verified': len(verified), 'approvalsBefore': len(approvals), 'approvalsAfter': len(after), 'progress': progress, 'qa': batch_qa}, ensure_ascii=False, indent=2), flush=True)
