import json
from pathlib import Path
import requests
import polib

root = Path(__file__).parent
rows = json.loads((root / 'current-rows.json').read_text())
sel = rows[:50]
fixes = {
    13: ('Fel i dataströmmen', 'Använder dataström för teknisk nätverksström; nuvarande strömningsfel leder tanken till medieströmning.'),
    14: ('Versionen av den inkommande dataströmmen stöds inte', 'Förtydligar att stream avser dataström och behåller den ursprungliga betydelsen.'),
    15: ('Servern har stängt dataströmmen', 'Gör stream-termen konsekvent med de närliggande protokollfelen.'),
    21: ('Servern erbjöd inte den TLS-kryptering som krävs', 'Återställer källans dåtid och innebörden att TLS-kryptering är ett krav, inte en begäran.'),
    23: ('Användaren eller systemet begärde att anslutningen skulle kopplas ned', 'Ersätter den oidiomatiska konstruktionen kopplas från med kopplas ned.'),
    32: ('Certifikatet är ännu inte aktivt.', 'Ersätter talspråkliga än med ännu i ett certifikatstatusmeddelande.'),
    34: ('Certifikatet har signerats av en aktör som inte är certifikatutfärdare.', 'Gör den tekniska innebörden tydlig och använder termbankens certifikatutfärdare.'),
    46: ('Kunde inte verifiera signaturen.', 'Lägger till bestämd form i den naturligare svenska feltexten.'),
}
reviewed = []
changes = []
for i, r in enumerate(sel, 1):
    source = r['source'].get('other', '')
    before = r['target'].get('other', '')
    if i in fixes:
        after, rationale = fixes[i]
        decision = 'change'
    else:
        after = before
        rationale = 'Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen och platshållarna fungerar i sammanhanget.'
        decision = 'keep'
    reviewed.append({
        'row': i,
        'resource': r['resource'],
        'resource_string_id': r['resource_string_id'],
        'translation_id': r['translation_id'],
        'source': source,
        'before': before,
        'after': after,
        'decision': decision,
        'rationale': rationale,
    })
    if after != before:
        changes.append({'row': i, 'translation_id': r['translation_id'], 'resource_string_id': r['resource_string_id'], 'source': source, 'before': before, 'after': after, 'rationale': rationale})

# Review artifacts are written before network mutations.
(root / 'line-review-0001-0050.json').write_text(json.dumps({'project': '0 A.D.', 'project_id': 'o:wildfire-games:p:0ad', 'source_order': [1, 50], 'rows_reviewed': len(reviewed), 'changes_proposed': len(changes), 'rows': reviewed}, ensure_ascii=False, indent=2) + '\n')
po = polib.POFile()
po.metadata = {'Project-Id-Version': '0 A.D.', 'Language': 'sv_SE', 'MIME-Version': '1.0', 'Content-Type': 'text/plain; charset=UTF-8', 'Content-Transfer-Encoding': '8bit'}
for x in reviewed:
    entry = polib.POEntry(msgctxt=x['resource_string_id'], msgid=x['source'], msgstr=x['after'])
    if x['row'] == 44:
        entry.flags.append('c-format')
    po.append(entry)
po.save(str(root / 'batch-0001-0050.sv.po'))

# Live preflight, write only the reviewed corrections, then verify every write.
env = {}
for line in (Path.home() / '.config/l10n/transifex.env').read_text().splitlines():
    if '=' in line and not line.startswith('#'):
        k, v = line.split('=', 1)
        env[k] = v.strip().strip('"').strip("'")
s = requests.Session()
s.headers.update({'Authorization': 'Bearer ' + env['TRANSIFEX_TOKEN'], 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
for change in changes:
    url = 'https://rest.api.transifex.com/resource_translations/' + change['translation_id']
    response = s.get(url, timeout=60)
    response.raise_for_status()
    live = response.json()['data']['attributes'].get('strings') or {}
    if live.get('other', '') != change['before']:
        raise RuntimeError(f"Preflight conflict for row {change['row']}: {live!r}")
    patch = s.patch(url, json={'data': {'type': 'resource_translations', 'id': change['translation_id'], 'attributes': {'strings': {'other': change['after']}, 'reviewed': True}}}, timeout=60)
    patch.raise_for_status()
    reread = s.get(url, timeout=60)
    reread.raise_for_status()
    attrs = reread.json()['data']['attributes']
    readback = attrs.get('strings') or {}
    change['readback'] = readback.get('other', '')
    change['readback_verified'] = change['readback'] == change['after']
    change['reviewed_flag'] = attrs.get('reviewed')
    if not change['readback_verified']:
        raise RuntimeError(f"Readback mismatch for row {change['row']}")
(root / 'line-review-0001-0050-readback.json').write_text(json.dumps({'project_id': 'o:wildfire-games:p:0ad', 'rows_read_back': len(changes), 'verified': sum(c['readback_verified'] for c in changes), 'changes': changes}, ensure_ascii=False, indent=2) + '\n')

# Store only the API-read-back values for the changed rows in the current snapshot.
by_id = {c['translation_id']: c for c in changes}
for r in rows:
    c = by_id.get(r['translation_id'])
    if c:
        r['target'] = {'other': c['readback']}
(root / 'current-rows.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')

# Swedish style analysis on the changed targets.
(root / 'batch-0001-targets.txt').write_text('\n'.join(c['after'] for c in changes) + '\n')
print(json.dumps({'rows_reviewed': len(reviewed), 'changes': len(changes), 'readback_verified': sum(c['readback_verified'] for c in changes)}, ensure_ascii=False))
