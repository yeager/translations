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
    1450: 'Det gick inte att skapa en vy för kalendern ”{0}”',
    1451: 'Det gick inte att skapa en vy för uppgiftslistan ”{0}”',
    1452: 'Det gick inte att skapa en vy för memolistan ”{0}”',
    1457: 'Misslyckades med att flytta en uppgift till uppgiftslistan ”{0}”',
    1472: 'Något gick fel när evenemanget visades',
    1474: 'Något gick fel när memot visades',
    1479: 'Evenemanget ”{0}” kommer att kopplas loss från sin serie och sparas som ett nytt fristående evenemang.',
    1480: '_Koppla loss och skapa en kopia',
    1526: 'Förfaller: %s',
    1527: 'Slutfördes: %s',
    1555: 'Det upprepas.',
    1558: 'Kalenderevenemanget saknar sammanfattning.',
    1559: 'evenemang i kalendervyn',
    1560: 'Ta fokus',
    1562: 'Den har inga evenemang.',
    1568: 'Visa fler evenemang',
    1569: 'Klicka här för att visa fler evenemang.',
    1575: '%s %s före start',
    1576: '%s %s efter start',
    1577: '%s vid start',
    1578: '%s %s före slutet',
    1579: '%s %s efter slutet',
    1580: '%s vid slutet',
}
for i, target in fixes.items():
    po[i].msgstr = target
po[1561].msgstr_plural = {0: 'Den har %d evenemang.', 1: 'Den har %d evenemang.'}
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
new_indices = [i for i in range(1440, 1520) if i not in by_index]
if len(new_indices) != 78:
    raise SystemExit(f'Expected 78 new rows, found {len(new_indices)}')
notes = {
    1450: 'Rephrased an awkward construction as a clear failure to create a calendar view.',
    1451: 'Rephrased an awkward construction as a clear failure to create a task-list view.',
    1452: 'Rephrased an awkward construction as a clear failure to create a memo-list view.',
    1457: 'Harmonized the failure construction with the surrounding calendar error messages.',
    1472: 'Corrected the duplicated verb and replaced a stiff temporal clause.',
    1474: 'Corrected the duplicated verb and replaced a stiff temporal clause.',
    1479: 'Added the missing Swedish infinitive marker in the future construction.',
    1480: 'Added the Swedish article for a natural button label; retained the K accelerator.',
}
for i in new_indices:
    rows.append({
        'msgid': po[i].msgid,
        'msgctxt': po[i].msgctxt or None,
        'po_index': i,
        'result': 'corrected' if (po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) else 'reviewed-no-change',
        'reviewed_date': '2026-12-05',
        'batch': 'batch-18',
        **({'review_note': notes[i]} if i in notes else {}),
    })
rows.sort(key=lambda r:r['po_index'])
m['reviewed_keys'] = rows
m['reviewed_count'] = len(rows)
m['remaining_count'] = 6388 - len(rows)
m.setdefault('batches', []).append({
    'batch': 'batch-18',
    'range': 'POT entries 1440–1519',
    'rows_reviewed': len(new_indices),
    'corrected': sum((po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) for i in new_indices),
    'reviewed_no_change': sum((po[i].msgstr == original[i].msgstr and po[i].msgstr_plural == original[i].msgstr_plural) for i in new_indices),
    'already_reviewed_rows_skipped': [1491, 1492],
    'follow_up_harmonizations': [],
})
manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
print('Batch 18: 80 reviewed; fixes applied:', len(fixes)+1, 'including one plural entry.')
print('Progress:', len(rows), 'reviewed;', 6388-len(rows), 'remain.')
