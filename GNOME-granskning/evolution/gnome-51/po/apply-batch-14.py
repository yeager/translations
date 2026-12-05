import hashlib
import json
from pathlib import Path

import polib

p = Path(__file__).parent
po_path = p / 'evolution.gnome-51.sv.reviewed.po'
original_path = p / 'evolution.gnome-51.sv.original.po'
manifest_path = p / 'row-review-progress.json'
po = polib.pofile(str(po_path))
original = polib.pofile(str(original_path))

fixes = {
    1043: '_Ledig/upptagen',
    1075: '_Chef',
    1084: '_Koordinater',
    1087: 'Å_rsdag',
    1101: 'Kunde inte hämta listan över fält som stöds: %s',
    1106: '”Fullständigt namn” får inte vara tomt',
    1109: 'D_elstat/län:',
    1112: 'Inget certifikat har angetts',
}
for i, target in fixes.items():
    po[i].msgstr = target
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
existing = [r for r in rows if r.get('batch') == 'batch-14']
if existing:
    new_indices = [r['po_index'] for r in existing]
else:
    new_indices = [i for i in range(1040, 1120) if i not in by_index]
    if len(new_indices) != 79:
        raise SystemExit(f'Expected 79 new rows, found {len(new_indices)}')
    notes = {
        1043: 'Harmonized the capitalization of Free/Busy with the approved Evolution term Ledig/upptagen.',
        1075: 'Translated the job-contact field Manager as Chef.',
        1084: 'Translated Geo as Koordinater; the field stores latitude and longitude.',
        1087: 'Translated the date field Anniversary as Årsdag and placed the accelerator on r.',
        1101: 'Replaced stiff erhålla wording with the natural UI verb hämta.',
        1106: 'Used natural validation wording and preserved the quoted field name.',
        1109: 'Harmonized the lower-case second address component with the reviewed State/Province label.',
        1112: 'Replaced an awkward fragment with a natural status label for an absent certificate.',
    }
    for i in new_indices:
        row = {
            'msgid': po[i].msgid,
            'msgctxt': po[i].msgctxt or None,
            'po_index': i,
            'result': 'corrected' if po[i].msgstr != original[i].msgstr else 'reviewed-no-change',
            'reviewed_date': '2026-12-05',
            'batch': 'batch-14',
        }
        if i in notes:
            row['review_note'] = notes[i]
        rows.append(row)
    rows.sort(key=lambda r: r['po_index'])
    m['reviewed_keys'] = rows
    m['reviewed_count'] = len(rows)
    m['remaining_count'] = 6388 - len(rows)
    m.setdefault('batches', []).append({
        'batch': 'batch-14',
        'range': 'POT entries 1040–1119',
        'rows_reviewed': len(new_indices),
        'corrected': sum(po[i].msgstr != original[i].msgstr for i in new_indices),
        'reviewed_no_change': sum(po[i].msgstr == original[i].msgstr for i in new_indices),
        'already_reviewed_rows_skipped': sorted(set(range(1040, 1120)) - set(new_indices)),
    })
    manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')

# Record the exact source files consulted for the corrected strings.
source_paths = []
for i in fixes:
    for path, _line in po[i].occurrences:
        path = path.removeprefix('../')
        if path not in source_paths:
            source_paths.append(path)
files = []
for path in source_paths:
    cache = p.parent / 'source-cache' / path.replace('/', '__')
    if not cache.is_file():
        raise SystemExit(f'Missing source cache for {path}')
    b = cache.read_bytes()
    files.append({'source_path': path, 'cache_file': cache.name,
                  'source_url': f'https://gitlab.gnome.org/GNOME/evolution/-/raw/gnome-51/{path}',
                  'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()})
source_manifest = {
    'project': 'GNOME Evolution', 'branch': 'gnome-51',
    'branch_commit': '8e57cd4fe3fe6a20bee513dc7d41058c6752a9a5',
    'checked_at': '2026-12-05T14:16:10Z',
    'purpose': 'Source context consulted for the eight corrections in POT entries 1040–1119.',
    'changed_entries': sorted(fixes), 'source_files': files,
}
(p / 'source-cache-batch-14-2026-12-05.json').write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + '\n')
print(f'Added {len(new_indices)} reviewed rows; {sum(po[i].msgstr != original[i].msgstr for i in new_indices)} corrections; {6388-len(rows)} remaining.')
