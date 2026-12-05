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
    1120: 'Skapad: %s',
    1125: 'Det gick inte att läsa in certifikatet:',
    1137: 'E-postadress innehåller',
    1138: 'Telefonnummer innehåller',
    1140: 'Evolution-adressbok',
    1146: 'Klicka för att öppna kartan för %s',
    1147: 'Öppna kartan',
    1153: 'Medlemmar i listan:',
    1167: 'Geografisk plats',
    1173: 'Befattning',
    1174: 'Chef',
    1175: 'Assistent',
    1177: 'Ledig/upptagen',
    1186: 'Medlemmar i listan',
    1187: 'Befattning',
    1194: 'En dubblettkontakt hittades',
    1195: 'Det finns redan en kontakt med samma namn eller e-postadress\ni den här mappen. Vill du spara ändringarna ändå?',
    1196: 'Det finns redan en kontakt med samma namn eller e-postadress\ni den här mappen. Vill du lägga till kontakten ändå?',
    1199: 'Kontakt med motstridiga uppgifter:',
}
for i, target in fixes.items():
    po[i].msgstr = target
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
new_indices = [i for i in range(1120, 1200) if i not in by_index]
if len(new_indices) != 80:
    raise SystemExit(f'Expected 80 new rows, found {len(new_indices)}')
notes = {
    1120: 'Certificate label; Swedish adjective agrees with the certificate.',
    1125: 'Rephrased the awkward error prefix as a natural Swedish error message.',
    1137: 'Made the contact field explicit and consistent with “Email begins with”.',
    1138: 'Expanded “Phone” to the actual contact field, phone number.',
    1140: 'Capitalized the Evolution product name in the accessible label.',
    1146: 'Added the definite article required by idiomatic Swedish.',
    1147: 'Added the definite article in the map action label.',
    1153: 'Rephrased the mailing-list heading for natural Swedish.',
    1167: 'Translated the geographic-coordinate field as a Swedish UI label.',
    1173: 'Used the established Swedish contact-field term for a job position.',
    1174: 'Translated the contact’s manager/supervisor field as Chef.',
    1175: 'Corrected the over-specific “Sekreterare” to the broader “Assistent”.',
    1177: 'Harmonized capitalization with the reviewed Free/Busy term.',
    1186: 'Rephrased the mailing-list heading for natural Swedish.',
    1187: 'Used the established Swedish term for a job title.',
    1194: 'Replaced the unidiomatic literal wording with a natural dialog title.',
    1195: 'Rewrote the duplicate-contact warning naturally while preserving its line break and meaning.',
    1196: 'Rewrote the duplicate-contact warning naturally while preserving its line break and meaning.',
    1199: 'Clarified that this contact has conflicting information in the merge dialog.',
}
for i in new_indices:
    row = {
        'msgid': po[i].msgid,
        'msgctxt': po[i].msgctxt or None,
        'po_index': i,
        'result': 'corrected' if po[i].msgstr != original[i].msgstr else 'reviewed-no-change',
        'reviewed_date': '2026-12-05',
        'batch': 'batch-15',
    }
    if i in notes:
        row['review_note'] = notes[i]
    rows.append(row)
rows.sort(key=lambda r: r['po_index'])
m['reviewed_keys'] = rows
m['reviewed_count'] = len(rows)
m['remaining_count'] = 6388 - len(rows)
m.setdefault('batches', []).append({
    'batch': 'batch-15',
    'range': 'POT entries 1120–1199',
    'rows_reviewed': len(new_indices),
    'corrected': sum(po[i].msgstr != original[i].msgstr for i in new_indices),
    'reviewed_no_change': sum(po[i].msgstr == original[i].msgstr for i in new_indices),
    'already_reviewed_rows_skipped': [],
})
manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
print(f'Added {len(new_indices)} reviewed rows; {sum(po[i].msgstr != original[i].msgstr for i in new_indices)} corrections; {6388-len(rows)} remaining.')
