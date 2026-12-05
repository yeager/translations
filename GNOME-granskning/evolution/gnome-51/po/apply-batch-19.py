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
    1526: 'Förfaller: %s',
    1527: 'Slutfördes: %s',
    1555: 'Det upprepas.',
    1558: 'Kalenderevenemang: Det saknar sammanfattning.',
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
new_indices = [i for i in range(1520, 1600) if i not in by_index]
if len(new_indices) != 80:
    raise SystemExit(f'Expected 80 new rows, found {len(new_indices)}')
notes = {
    1526: 'Corrected the task due-date label; the date indicates when the task is due.',
    1527: 'Rephrased the completed timestamp as a natural Swedish past-tense label.',
    1555: 'Rephrased the accessibility description as a natural Swedish verb.',
    1558: 'Rephrased the accessibility summary while preserving its label and colon.',
    1559: 'Rephrased the calendar event accessibility description naturally.',
    1560: 'Replaced a literal translation of the accessibility action with idiomatic Swedish.',
    1561: 'Used the correct feminine pronoun for “view” and retained the plural placeholder.',
    1562: 'Used the correct feminine pronoun for “view”.',
    1568: 'Replaced an unnatural compound with a direct accessible action label.',
    1569: 'Removed the comma splice and clarified the action.',
    1575: 'Rephrased the reminder timing naturally.',
    1576: 'Rephrased the reminder timing naturally.',
    1577: 'Rephrased the reminder timing naturally.',
    1578: 'Rephrased the reminder timing naturally.',
    1579: 'Rephrased the reminder timing naturally.',
    1580: 'Rephrased the reminder timing naturally.',
}
for i in new_indices:
    rows.append({
        'msgid': po[i].msgid,
        'msgctxt': po[i].msgctxt or None,
        'po_index': i,
        'result': 'corrected' if (po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) else 'reviewed-no-change',
        'reviewed_date': '2026-12-05',
        'batch': 'batch-19',
        **({'review_note': notes[i]} if i in notes else {}),
    })
rows.sort(key=lambda r:r['po_index'])
m['reviewed_keys'] = rows
m['reviewed_count'] = len(rows)
m['remaining_count'] = 6388 - len(rows)
m.setdefault('batches', []).append({
    'batch': 'batch-19',
    'range': 'POT entries 1520–1599',
    'rows_reviewed': len(new_indices),
    'corrected': sum((po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) for i in new_indices),
    'reviewed_no_change': sum((po[i].msgstr == original[i].msgstr and po[i].msgstr_plural == original[i].msgstr_plural) for i in new_indices),
    'already_reviewed_rows_skipped': [],
    'follow_up_harmonizations': [],
})
manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
print('Batch 19 reviewed:', len(new_indices), 'new rows.')
print('Corrected:', m['batches'][-1]['corrected'], 'unchanged:', m['batches'][-1]['reviewed_no_change'])
print('Progress:', len(rows), 'reviewed;', 6388-len(rows), 'remain.')
