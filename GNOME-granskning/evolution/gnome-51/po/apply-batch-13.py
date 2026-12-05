import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import polib

p = Path(__file__).parent
po_path = p / 'evolution.gnome-51.sv.reviewed.po'
original_path = p / 'evolution.gnome-51.sv.original.po'
manifest_path = p / 'row-review-progress.json'
po = polib.pofile(str(po_path))
original = polib.pofile(str(original_path))

fixes = {
    968: 'Det gick inte att läsa in certifikatet: %s',
    973: 'Det gick inte att spara certifikatet: %s',
    974: 'Välj en bild för kontakten',
    979: 'Kontaktuppgifterna är ogiltiga:\n\n',
    980: '”%s” kan inte vara ett framtida datum',
    981: '”%s” måste anges som ett fullständigt datum',
    982: 'Fältet ”%s” är tomt',
    990: 'Det gick inte att hitta kontakten',
    991: 'Snabbregistrering av kontakt',
    992: '_Redigera hela kontakten',
    1019: 'Lägg till en e-postadress i listan',
    1020: 'Ta bort en e-postadress från listan',
    1026: '_Nederst',
    1027: 'Det gick inte att lägga till kontaktlistan',
    1028: 'Det gick inte att ändra kontaktlistan',
    1029: 'Medlemmar i kontaktlistan',
    1038: 'Visa på karta',
}
for i, target in fixes.items():
    po[i].msgstr = target
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
existing_batch_rows = [r for r in rows if r.get('batch') == 'batch-13']
if existing_batch_rows:
    new_indices = [r['po_index'] for r in existing_batch_rows]
else:
    new_indices = [i for i in range(960, 1040) if i not in by_index]
    if len(new_indices) != 73:
        raise SystemExit(f'Expected 73 new rows, found {len(new_indices)}')
    for i in new_indices:
        row = {
            'msgid': po[i].msgid,
            'msgctxt': po[i].msgctxt or None,
            'po_index': i,
            'result': 'corrected' if po[i].msgstr != original[i].msgstr else 'reviewed-no-change',
            'reviewed_date': '2026-12-05',
            'batch': 'batch-13',
        }
        if i in fixes:
            row['review_note'] = {
                968: 'Replaced literal failure wording with natural Swedish error text.',
                973: 'Replaced literal failure wording with natural Swedish error text.',
                974: 'Removed stiff demonstrative phrasing from dialog title.',
                979: 'Used natural Swedish compound for contact data and corrected agreement.',
                980: 'Shortened and naturalized future-date validation wording.',
                981: 'Replaced uncommon calque with a clear requirement for a complete date.',
                982: 'Added a generic noun so the message agrees regardless of the field name.',
                990: 'Used idiomatic Swedish failure message with definite object.',
                991: 'Translated Quick-Add as a contact-registration action, not an insertion.',
                992: 'Translated the button as the action of opening the full contact editor.',
                1019: 'Made the singular email address explicit and corrected the preposition.',
                1020: 'Matched the singular source and clarified the list operation.',
                1026: 'Replaced the unnatural position label with its Swedish counterpart.',
                1027: 'Used a direct and idiomatic failure message for adding the list.',
                1028: 'Used a direct and idiomatic failure message for changing the list.',
                1029: 'Added the definite form required by the Swedish phrase.',
                1038: 'Used idiomatic Swedish tooltip wording for showing a location on a map.',
            }[i]
        rows.append(row)
    rows.sort(key=lambda r: r['po_index'])
    m['reviewed_keys'] = rows
    m['reviewed_count'] = len(rows)
    m['remaining_count'] = 6388 - len(rows)
    m.setdefault('batches', []).append({
        'batch': 'batch-13',
        'range': 'POT entries 960–1039',
        'rows_reviewed': len(new_indices),
        'corrected': sum(po[i].msgstr != original[i].msgstr for i in new_indices),
        'reviewed_no_change': sum(po[i].msgstr == original[i].msgstr for i in new_indices),
        'already_reviewed_rows_skipped': sorted(set(range(960, 1040)) - set(new_indices)),
    })
    manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')

# Current-source cache manifest: the generated .ui.h/.etspec.h references are
# represented by their checked-in source files; successful raw source files are
# individually hashed and point to the current gnome-51 branch.
source_paths = []
for i in range(960, 1040):
    for path, _line in po[i].occurrences:
        path = path.removeprefix('../')
        if path not in source_paths:
            source_paths.append(path)
replacements = {
    'src/plugins/email-custom-header/org-gnome-email-custom-header.ui.h': 'src/plugins/email-custom-header/org-gnome-email-custom-header.ui',
    'src/addressbook/gui/contact-editor/fullname.ui.h': 'src/addressbook/gui/contact-editor/fullname.ui',
    'src/e-util/e-table-config.ui.h': 'src/e-util/e-table-config.ui',
    'src/e-util/e-timezone-dialog.ui.h': 'src/e-util/e-timezone-dialog.ui',
    'src/mail/mail-config.ui.h': 'src/mail/mail-config.ui',
    'src/smime/gui/smime-ui.ui.h': 'src/smime/gui/smime-ui.ui',
    'src/addressbook/gui/widgets/e-addressbook-view.etspec.h': 'src/addressbook/gui/widgets/e-addressbook-view.etspec',
    'src/addressbook/gui/contact-list-editor/contact-list-editor.ui.h': 'src/addressbook/gui/contact-list-editor/contact-list-editor.ui',
    'src/e-util/filter.ui.h': 'src/e-util/filter.ui',
}
files = []
for path in source_paths:
    actual = replacements.get(path, path)
    cache = p.parent / 'source-cache' / actual.replace('/', '__')
    if not cache.is_file():
        # Files already recorded in earlier source-cache manifests remain valid.
        raise SystemExit(f'Missing checked-in source cache for {path} (expected {actual})')
    b = cache.read_bytes()
    files.append({
        'source_path': actual,
        'pot_reference_path': path,
        'cache_file': cache.name,
        'source_url': f'https://gitlab.gnome.org/GNOME/evolution/-/raw/gnome-51/{actual}',
        'bytes': len(b),
        'sha256': hashlib.sha256(b).hexdigest(),
        'generated_reference': actual != path,
    })
source_manifest = {
    'project': 'GNOME Evolution',
    'branch': 'gnome-51',
    'branch_commit': '8e57cd4fe3fe6a20bee513dc7d41058c6752a9a5',
    'checked_at': '2026-12-05T13:57:57Z',
    'purpose': 'Source context for POT entries 960–1039. Generated .ui.h and .etspec.h references point to their checked-in UI/etspec source files.',
    'referenced_files': len(source_paths),
    'source_files': files,
    'generated_references_without_checked_in_sources': [path for path in source_paths if path in replacements],
}
(p / 'source-cache-batch-13-2026-12-05.json').write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + '\n')
print(f'Added {len(new_indices)} reviewed rows; {sum(po[i].msgstr != original[i].msgstr for i in new_indices)} corrections; {6388-len(rows)} remaining.')
