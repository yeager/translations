import json, keyring, re, time
from datetime import datetime, timezone
from pathlib import Path
import requests

D = Path(__file__).parent
base = 'https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605'
fixes = json.loads((D / 'proposed-updates.json').read_text())
live = json.loads((D / 'live-readback.json').read_text())
refs = json.loads((D / 'references-readback.json').read_text())
rows = {r['key']: r for r in live['rows']}
owner_key = 'component::lcn::config::step::user::data::sk_num_tries'
owner = refs['owners'][owner_key]
owner_alias = 'component::lcn::config::step::reconfigure::data::sk_num_tries'
entries = []
for key, after in fixes.items():
    if key == owner_key:
        before = owner['sv']
        translation_id = owner['sv_translation_id']
        english = owner['en']
        key_id = owner['key_id']
    else:
        row = rows[key]
        before = row['swedish']
        translation_id = row['swedish_translation_id']
        english = row['source_lokalise']
        key_id = row['key_id']
    expected = sorted(re.findall(r'\{[^{}]+\}', english))
    assert sorted(re.findall(r'\{[^{}]+\}', before)) == expected, key
    assert sorted(re.findall(r'\{[^{}]+\}', after)) == expected, key

    session = requests.Session()
    token = keyring.get_password('lokalise', 'api_token')
    assert token
    session.headers.update({'X-Api-Token': token, 'Accept': 'application/json', 'Content-Type': 'application/json'})
    url = f'{base}/translations/{translation_id}'
    current_response = session.get(url, params={'cache_bust': time.time_ns()}, timeout=45)
    current_response.raise_for_status()
    current = current_response.json()['translation']['translation']
    assert current == before, (key, current, before)
    update_response = session.put(url, json={'translation': after}, timeout=45)
    update_response.raise_for_status()
    readback_response = session.get(url, params={'cache_bust': time.time_ns()}, timeout=45)
    readback_response.raise_for_status()
    readback = readback_response.json()['translation']['translation']
    assert readback == after, (key, readback, after)
    entries.append({
        'key': key, 'key_id': str(key_id), 'translation_id': str(translation_id),
        'en': english, 'before': before, 'after': readback,
        'status': 'saved-and-read-back',
        'verification': 'Lokalise API GET before, PUT update, cache-busted GET readback',
    })

    if key == owner_key:
        alias_row = rows[owner_alias]
        alias_url = f"{base}/translations/{alias_row['swedish_translation_id']}"
        alias_response = session.get(alias_url, params={'cache_bust': time.time_ns()}, timeout=45)
        alias_response.raise_for_status()
        alias_value = alias_response.json()['translation']['translation']
        assert alias_value == after, (owner_alias, alias_value, after)
        entries[-1]['reference_alias_readback'] = {
            'key': owner_alias, 'translation_id': alias_row['swedish_translation_id'],
            'translation': alias_value,
        }

result = {
    'saved_at': datetime.now(timezone.utc).isoformat(),
    'source_revision': live['source_revision'],
    'count': len(entries),
    'changes': entries,
}
(D / 'changes-readback.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print('saved and read back', len(entries), 'translations')
