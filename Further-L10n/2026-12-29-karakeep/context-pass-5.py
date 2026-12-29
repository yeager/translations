from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
path = root / 'proposed/apps/mobile/lib/i18n/locales/sv.json'
data = json.loads(path.read_text())
fixes = {
    'bookmarks.asset_no_video': 'Filen har ingen video.',
    'bookmarks.discard_changes_title': 'Förkasta ändringarna?',
    'bookmarks.discard': 'Förkasta',
    'lists.parent_label': 'Överordnad lista',
    'lists.no_parent': 'Ingen överordnad lista',
    'lists.parent_unavailable': 'Den överordnade listan är inte tillgänglig',
    'lists.parent_hint': 'Öppnar vyn för att välja överordnad lista',
    'lists.parent_a11y_label': 'Överordnad lista: {{name}}',
    'sharing.some_files_failed': '{{failed}} av {{total}} filer kunde inte sparas',
    'attachments.upload_file': 'Ladda upp fil',
    'attachments.upload_interrupted': 'Uppladdningen misslyckades. Kontrollera anslutningen och försök igen.',
}
changes = []
for key, value in fixes.items():
    node = data
    parts = key.split('.')
    for part in parts[:-1]:
        node = node[part]
    old = node[parts[-1]]
    if old != value:
        changes.append((key, old, value))
        node[parts[-1]] = value
if changes:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    with (root / 'context-pass-5.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t')
        writer.writerow(['key', 'previous', 'revised'])
        writer.writerows(changes)
print(len(changes), 'corrections')
