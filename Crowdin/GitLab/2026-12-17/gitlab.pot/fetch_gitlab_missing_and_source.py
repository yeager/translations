#!/usr/bin/env python3
"""Capture today's GitLab component metadata and complete source snapshot."""
import json, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path
import secretstorage

OUT = Path(__file__).parent
PID, FID = 288872, 16
items = secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items()
token = next(i for i in items if i.get_attributes().get('service') == 'crowdin').get_secret().decode()

def req(path):
    for attempt in range(8):
        request = urllib.request.Request('https://api.crowdin.com/api/v2' + path,
            headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 429 or error.code >= 500:
                time.sleep(max(float(error.headers.get('Retry-After', '1')), min(30, 2 ** attempt)))
                continue
            raise RuntimeError(f'{path} HTTP {error.code}: {error.read().decode()[:300]}')
    raise RuntimeError('Crowdin retries exhausted')

def pages(path):
    result, offset = [], 0
    while True:
        sep = '&' if '?' in path else '?'
        page = req(path + sep + f'limit=500&offset={offset}')['data']
        result.extend(row['data'] for row in page)
        if len(page) < 500:
            return result
        offset += 500
        time.sleep(0.15)

project = next(x for x in pages('/projects?') if x['id'] == PID)
files = pages(f'/projects/{PID}/files?')
progress = pages(f'/projects/{PID}/languages/sv-SE/progress?')
file = next(x for x in files if x['id'] == FID)
stat = next(x for x in progress if x['fileId'] == FID)
query = f'id of file = {FID} and count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
missing = []
offset = 0
while True:
    suffix = urllib.parse.urlencode({'croql': query, 'limit': 500, 'offset': offset})
    rows = req(f'/projects/{PID}/strings?{suffix}')['data']
    missing.extend(row['data'] for row in rows)
    if len(rows) < 500:
        break
    offset += 500
    time.sleep(0.15)
assert len(missing) == 41, (len(missing), stat)
preflight = {'checkedAt': '2026-12-17', 'project': {k: project.get(k) for k in ('id','name','identifier','sourceLanguageId','targetLanguageIds','workflowId')}, 'file': file, 'progress': stat, 'missingStringCount': len(missing), 'missingStrings': missing}
OUT.joinpath('component-preflight-and-missing.json').write_text(json.dumps(preflight, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'project': preflight['project'], 'file': {k:file.get(k) for k in ('id','name','path','status','type')}, 'progress':stat, 'missing_rows':len(missing), 'missing_ids':[x['id'] for x in missing]}, ensure_ascii=False))
