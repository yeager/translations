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
    1201: 'Adressboken kan inte öppnas. Den är antingen inte markerad för användning i frånkopplat läge eller så har innehållet inte hämtats för det ännu. Öppna adressboken en gång när du är ansluten till nätet så hämtas innehållet.',
    1202: 'Adressboken kan inte öppnas. Kontrollera att sökvägen %s finns och att du har behörighet att använda den.',
    1203: 'Den här versionen av Evolution saknar inbyggt LDAP-stöd. Om du vill använda LDAP i Evolution måste du installera ett Evolution-paket med LDAP-stöd.',
    1206: 'Sökningen gav fler träffar än vad servern kan\nreturnera eller Evolution kan visa.\nFörfina sökningen eller höj resultatgränsen i\nkatalogserverns inställningar för adressboken.',
    1207: 'Sökningen överskred serverns tidsgräns eller gränsen som har\nangetts för adressboken. Gör sökningen mer specifik eller\nhöj tidsgränsen i katalogserverns inställningar\nför adressboken.',
    1208: 'Adressbokens bakände kunde inte tolka sökningen. %s',
    1209: 'Adressbokens bakände vägrade att utföra sökningen. %s',
    1210: 'Sökningen kunde inte slutföras. %s',
    1211: 'card.vcf',
    1218: 'Det gick inte att hämta vyn för adressboken',
    1219: 'Sökningen avbröts',
    1220: 'Det gick inte att ändra kontaktkortet',
    1228: 'Söker efter kontakter…',
    1229: 'Det gick inte att hämta kontakterna på grund av ett okänt fel',
    1237: 'Om du öppnar %d kontakter öppnas även %d nya fönster.\nVill du verkligen visa alla dessa kontakter?',
    1240: 'Sortera som',
    1245: 'Assistentens telefon',
    1246: 'Arbetstelefon',
    1247: 'Arbetstelefon 2',
    1248: 'Arbetsfax',
    1249: 'Återuppringningsnummer',
    1254: 'Fax (hem)',
    1260: 'Primärt telefonnummer',
    1265: 'Befattning',
    1269: 'Hemadress, gata',
    1270: 'Hemadress, tillägg',
    1271: 'Hemadress, postbox',
    1272: 'Hemadress, ort',
    1273: 'Hemadress, postnummer',
    1274: 'Hemadress, län/delstat',
    1275: 'Hemadress, land',
    1276: 'Arbetsadress, gata',
    1277: 'Arbetsadress, tillägg',
    1278: 'Arbetsadress, postbox',
    1279: 'Arbetsadress, ort',
}
for i, target in fixes.items():
    if i == 1237:
        po[i].msgstr_plural = {0: target, 1: target}
    else:
        po[i].msgstr = target
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
new_indices = [i for i in range(1200, 1280) if i not in by_index]
if len(new_indices) != 80:
    raise SystemExit(f'Expected 80 new rows, found {len(new_indices)}')
notes = {
    1201: 'Used the existing Evolution term “frånkopplat läge” and removed repeated, awkward wording.',
    1202: 'Rephrased the permission error naturally while preserving the %s path placeholder.',
    1203: 'Replaced the calque “inkompilerat” with a concise explanation of missing LDAP support.',
    1206: 'Rephrased the search size-limit error and retained its four-line structure.',
    1207: 'Corrected the wrong “result limit” meaning to the source’s time limit; retained four lines.',
    1208: 'Used “sökning” for query and the established GNOME term “bakände”.',
    1209: 'Used “sökning” for query and the established GNOME term “bakände”.',
    1210: 'Translated “did not complete successfully” as a natural Swedish error message.',
    1211: 'Restored the literal filename; the source comment explicitly says this is a filename.',
    1218: 'Replaced the awkward “bokvy” wording with “vyn för adressboken”.',
    1219: 'Added the definite form for a natural Swedish status message.',
    1220: 'Clarified that “card” means a contact card in this address-book context.',
    1228: 'Removed the unnecessary definite form in this loading status.',
    1229: 'Rephrased the error as natural Swedish.',
    1237: 'Rephrased the warning idiomatically while preserving both %d placeholders and the line break in both plural forms.',
    1240: 'Corrected “File As”: this is the contact’s sort/display name, not archiving.',
    1245: 'Corrected the overly narrow “Sekreterare” term to “Assistent”.',
    1246: 'Translated the business contact phone field as the Swedish “Arbetstelefon”.',
    1247: 'Harmonized the second business phone field with “Arbetstelefon”.',
    1248: 'Harmonized the business fax field with the work contact fields.',
    1249: 'Replaced the literal, awkward compound with a natural Swedish label.',
    1254: 'Rephrased the home fax column label naturally.',
    1260: 'Corrected the grammatical gender and clarified that this is a phone number.',
    1265: 'Used “Befattning” consistently for the contact’s job title.',
    1269: 'Rephrased the home address field label as a compact Swedish table heading.',
    1270: 'Clarified the extended address as an address line/addition.',
    1271: 'Rephrased the home postbox field label consistently.',
    1272: 'Used the Swedish address term “ort” in place of city.',
    1273: 'Rephrased the home postal-code field label consistently.',
    1274: 'Rephrased the region/state field label consistently.',
    1275: 'Rephrased the home country field label consistently.',
    1276: 'Rephrased the work address field label and used “Arbetsadress”.',
    1277: 'Rephrased the extended work address as an address line/addition.',
    1278: 'Rephrased the work postbox field label consistently.',
    1279: 'Used “Arbetsadress” and the Swedish address term “ort”.',
}
for i in new_indices:
    changed = po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural
    row = {
        'msgid': po[i].msgid,
        'msgctxt': po[i].msgctxt or None,
        'po_index': i,
        'result': 'corrected' if changed else 'reviewed-no-change',
        'reviewed_date': '2026-12-05',
        'batch': 'batch-16',
    }
    if i in notes:
        row['review_note'] = notes[i]
    rows.append(row)
rows.sort(key=lambda r: r['po_index'])
m['reviewed_keys'] = rows
m['reviewed_count'] = len(rows)
m['remaining_count'] = 6388 - len(rows)
m.setdefault('batches', []).append({
    'batch': 'batch-16',
    'range': 'POT entries 1200–1279',
    'rows_reviewed': len(new_indices),
    'corrected': sum((po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) for i in new_indices),
    'reviewed_no_change': sum((po[i].msgstr == original[i].msgstr and po[i].msgstr_plural == original[i].msgstr_plural) for i in new_indices),
    'already_reviewed_rows_skipped': [],
})
manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
changed_count=sum((po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) for i in new_indices)
print(f'Added {len(new_indices)} reviewed rows; {changed_count} corrections; {6388-len(rows)} remaining.')
