import json
import pathlib
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

OUT = pathlib.Path(__file__).parent
TOKEN = next(line.split('=', 1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE = 'https://rest.api.transifex.com'
HEADERS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as response:
        return json.load(response)


def patch(row, strings):
    payload = {'data': {'type': 'resource_translations', 'id': row['translation_id'], 'attributes': {'strings': strings}}}
    req = urllib.request.Request(BASE + '/resource_translations/' + row['translation_id'], data=json.dumps(payload, ensure_ascii=False).encode(), headers=HEADERS, method='PATCH')
    with urllib.request.urlopen(req, timeout=60) as response:
        written = json.load(response)['data']['attributes'].get('strings') or {}
    live = get(BASE + '/resource_translations/' + row['translation_id'])['data']['attributes']
    if written != strings or live.get('strings') != strings:
        raise RuntimeError('API readback mismatch for ' + row['translation_id'])
    return live


snapshot = json.loads((OUT / 'memories-live-fresh.json').read_text())
rows = snapshot['rows'][:40]
changes = {
    rows[3]['source_id']: {'other': 'Snabb, modern och avancerad lösning för fotohantering'},
    rows[33]['source_id']: {'other': 'Öppna administrationspanelen och kontrollera att appen Memories är rätt konfigurerad.'},
}
notes = {
    rows[3]['source_id']: 'Ersätter det felaktiga särskrivningsbindestrecket i fotohanterings-svit och gör produktbeskrivningen idiomatisk på svenska.',
    rows[33]['source_id']: 'Rättar den onaturliga frasen försäkra dig om och gör appens syftning tydlig.',
}
for index, row in enumerate(rows, 1):
    row['review_position'] = index
    row['target_before'] = row['target']
    row['target_after'] = changes.get(row['source_id'], row['target'])
    row['decision'] = 'change' if row['source_id'] in changes else 'keep'
    row['review_reason'] = notes.get(row['source_id'], 'Befintlig svensk text granskad mot källa, förekomster, grammatik, register, terminologi och platshållare; behålls.')
    if row['source_id'] in changes:
        # Avoid overwriting concurrent edits made after the snapshot.
        live = get(BASE + '/resource_translations/' + row['translation_id'])['data']['attributes']
        if (live.get('strings') or {}) != row['target_before']:
            raise RuntimeError('Live target changed since snapshot: ' + row['source_id'])
        if bool(live.get('reviewed')) != bool(row['reviewed']) or bool(live.get('proofread')) != bool(row['proofread']):
            raise RuntimeError('Review flags changed since snapshot: ' + row['source_id'])
        current = patch(row, row['target_after'])
        row['api_readback'] = True
        row['reviewed_after'] = current.get('reviewed')
        row['proofread_after'] = current.get('proofread')
    else:
        row['api_readback'] = False

# Check source and target placeholder sets in each reviewed row.
import re
placeholder = re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def tokens(value):
    return Counter(placeholder.findall(value))
for row in rows:
    for form, source in row['source'].items():
        if tokens(source) != tokens(row['target_after'].get(form, '')):
            raise RuntimeError('Placeholder mismatch at row %d form %s' % (row['review_position'], form))

result = {'project': 'Nextcloud', 'resource': 'memories', 'date': '2026-12-14', 'batch': 1, 'start_position': 1, 'end_position': len(rows), 'row_count': len(rows), 'changes': len(changes), 'review_decisions': len(rows), 'api_readbacks': sum(row['api_readback'] for row in rows), 'placeholder_mismatches': 0, 'rows': rows}
(OUT / 'memories-batch-0001-reviewed.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
# Keep a cumulative row-level ledger for completed batches.
(OUT / 'memories-reviewed.json').write_text(json.dumps({'project': 'Nextcloud', 'resource': 'memories', 'date': '2026-12-14', 'row_count': len(rows), 'rows': rows}, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ('batch', 'start_position', 'end_position', 'row_count', 'changes', 'api_readbacks', 'placeholder_mismatches')}, ensure_ascii=False))
