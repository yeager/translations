import json
from pathlib import Path
import requests

OUT = Path(__file__).parent
live = json.loads((OUT.parent / 'main-rows-2401-2480' / 'resource-translations-live.json').read_text())
selected = {
    'Decrease to make peaks fall faster.': 'Minska värdet för att topparna ska sjunka snabbare.',
    'Zero padding': 'Nollfyllnad',
    ' steps larger than input block': ' steg större än indatablocket',
    'Discard MIDI connections': 'Ta bort MIDI-anslutningar',
    'Show fader ticks': 'Visa markeringar på volymreglagen',
    'Set as ghost in automation editor': 'Visa som spökklipp i automationsredigeraren',
    'Let sample previews continue when mouse is released': 'Fortsätt spela upp ljudprov när musknappen släpps',
    'Grab closest': 'Dra i närmaste loopmarkör',
}
by_source = {}
for source, target in selected.items():
    rows = [r for r in live if r['source'] == source]
    if source == 'Set as ghost in automation editor':
        rows = [r for r in rows if 'MidiClipView' in (r.get('context') or '') or 'SampleClipView' in (r.get('context') or '')]
    elif source == 'Grab closest':
        rows = [r for r in rows if 'SetupDialog' in (r.get('context') or '')]
    if not rows:
        raise SystemExit(f'No eligible live string for {source!r}')
    by_source[source] = (rows, target)
changes = []
for source, (rows, target) in by_source.items():
    for row in rows:
        if row['translation'] != target:
            changes.append({'id': row['id'], 'order': row['order'], 'source': source,
                            'context': row.get('context'), 'before': row['translation'], 'after': target})

# Verify every live source and old value before writing.
env = Path.home() / '.config/l10n/transifex.env'
token = next(x.split('=', 1)[1] for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h = {'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.api+json',
     'Content-Type': 'application/vnd.api+json;profile="bulk"'}
for x in changes:
    r = requests.get('https://rest.api.transifex.com/resource_translations/' + x['id'],
                     headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.api+json'}, timeout=60)
    r.raise_for_status()
    attrs = r.json()['data']['attributes']
    if (attrs.get('strings') or {}).get('other') != x['before']:
        raise SystemExit(f"Live source/target changed before patch: {x['source']!r}")
if changes:
    payload = {'data': [{'type': 'resource_translations', 'id': x['id'],
                         'attributes': {'strings': {'other': x['after']}}} for x in changes]}
    response = requests.patch('https://rest.api.transifex.com/resource_translations', headers=h,
                              json=payload, timeout=90)
    response.raise_for_status()

readback = []
for source, (rows, target) in by_source.items():
    for row in rows:
        r = requests.get('https://rest.api.transifex.com/resource_translations/' + row['id'],
                         headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.api+json'}, timeout=60)
        r.raise_for_status()
        actual = (r.json()['data']['attributes'].get('strings') or {}).get('other')
        if actual != target:
            raise SystemExit(f'Readback mismatch: {source!r}: {actual!r} != {target!r}')
        readback.append({'id': row['id'], 'order': row['order'], 'source': source,
                         'context': row.get('context'), 'translation': actual, 'changed': actual != row['translation']})
(OUT / 'changes.json').write_text(json.dumps(changes, ensure_ascii=False, indent=2) + '\n')
(OUT / 'readback.json').write_text(json.dumps(readback, ensure_ascii=False, indent=2) + '\n')
print('updated and verified', len(changes), 'translation rows across', len(selected), 'reviewed source strings')
for x in changes: print(x['order'], x['source'], '=>', x['after'])
