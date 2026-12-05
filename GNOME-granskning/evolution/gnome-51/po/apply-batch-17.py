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
    1280: 'Arbetsadress, postnummer',
    1281: 'Arbetsadress, delstat/län',
    1282: 'Arbetsadress, land',
    1283: 'Annan adress, gata',
    1284: 'Annan adress, tillägg',
    1285: 'Annan adress, postbox',
    1286: 'Annan adress, ort',
    1287: 'Annan adress, postnummer',
    1288: 'Annan adress, delstat/län',
    1289: 'Annan adress, land',
    1290: 'Det gick inte att spara ändringarna',
    1293: '_Befattning:',
    1294: '_Företag:',
    1297: 'Sök efter kontakter\n\neller dubbelklicka här för att skapa en ny kontakt.',
    1298: 'Det finns inga objekt att visa i den här vyn.\n\nDubbelklicka här för att skapa en ny kontakt.',
    1299: 'Sök efter en kontakt.',
    1300: 'Det finns inga objekt att visa i den här vyn.',
    1301: 'Karta över kontakter',
    1306: 'Det går inte att öppna .csv-filen',
    1307: 'Outlook-kontakter i CSV-format eller tabbseparerat format (.csv, .tab)',
    1308: 'Importör för Outlook-kontakter i CSV-format och tabbseparerat format',
    1309: 'Mozilla-kontakter i CSV-format eller tabbseparerat format (.csv, .tab)',
    1310: 'Importör för Mozilla-kontakter i CSV-format och tabbseparerat format',
    1311: 'Evolution-kontakter i CSV-format eller tabbseparerat format (.csv, .tab)',
    1312: 'Importör för Evolution-kontakter i CSV-format och tabbseparerat format',
    1313: 'Det går inte att öppna .ldif-filen',
    1314: 'LDAP:s datautbytesformat (.ldif)',
    1315: 'LDIF-importör för Evolution',
    1317: 'Evolution-importör för vCard',
    1319: 'E-post (arbete)',
    1320: 'E-post (hem)',
    1322: 'SIP (arbete)',
    1323: 'SIP (hem)',
    1341: 'Om du inte skickar ett avbokningsmeddelande kanske de andra deltagarna inte får veta att sammanträdet har ställts in.',
    1344: 'Vill du skicka ett meddelande till organisatören om att sammanträdet har tagits bort?',
    1345: 'Om du inte skickar ett meddelande om att sammanträdet har tagits bort kanske organisatören inte får veta det.',
    1346: 'Är du säker på att du vill ta bort det här sammanträdet?',
    1347: 'All information om sammanträdet tas bort och kan inte återställas.',
    1348: 'All information om sammanträdet tas bort och kan inte återställas. Om du inte skickar ett avbokningsmeddelande kanske de andra deltagarna inte får veta att sammanträdet har ställts in.',
    1351: 'All information om sammanträdet tas bort och kan inte återställas. Om du inte skickar ett meddelande om att sammanträdet har tagits bort kanske organisatören inte får veta det.',
    1352: 'Är du säker på att du vill ta bort sammanträdet ”{0}”?',
    1353: 'Om du inte skickar ett avbokningsmeddelande kanske de andra deltagarna inte får veta att uppgiften har tagits bort.',
    1354: 'Om du inte skickar ett meddelande om att uppgiften har tagits bort kanske organisatören inte får veta det.',
    1355: 'Är du säker på att du vill ta bort den här uppgiften?',
    1356: 'All information om uppgiften tas bort och kan inte återställas.',
    1357: 'Vill du skicka ett avbokningsmeddelande för det här memot?',
    1358: 'Om du inte skickar ett avbokningsmeddelande kanske de andra deltagarna inte får veta att memot har tagits bort.',
    1359: 'Vill du skicka ett meddelande till organisatören om att memot har tagits bort?',
}
for i, target in fixes.items():
    po[i].msgstr = target
# Harmonize the State/Province order with the established Evolution term.
po[1274].msgstr = 'Hemadress, delstat/län'
po.save(str(po_path))

m = json.loads(manifest_path.read_text())
rows = m['reviewed_keys']
by_index = {r['po_index']: r for r in rows}
new_indices = [i for i in range(1280, 1360) if i not in by_index]
if len(new_indices) != 80:
    raise SystemExit(f'Expected 80 new rows, found {len(new_indices)}')
notes = {
    1280: 'Harmonized the work address field with the address labels reviewed in batch 16.',
    1281: 'Harmonized the address field with Evolution’s State/Province term Delstat/län.',
    1282: 'Harmonized the work address field with the address labels reviewed in batch 16.',
    1283: 'Rephrased the other-address field label consistently.',
    1284: 'Clarified the extended address as an address-line addition.',
    1285: 'Rephrased the other-address postbox field consistently.',
    1286: 'Used the Swedish address term “ort”.',
    1287: 'Rephrased the other-address postal-code field consistently.',
    1288: 'Harmonized the address field with Evolution’s State/Province term Delstat/län.',
    1289: 'Rephrased the other-address country field consistently.',
    1290: 'Replaced an awkward error fragment with a natural Swedish message.',
    1293: 'Used “Befattning” consistently for the contact’s job title.',
    1294: 'Rephrased the bulk-edit field label and retained an accelerator.',
    1297: 'Rephrased the empty contact-view prompt naturally.',
    1298: 'Used an idiomatic Swedish demonstrative in the view prompt.',
    1299: 'Rephrased the contact-search prompt naturally.',
    1300: 'Used an idiomatic Swedish demonstrative in the empty-view message.',
    1301: 'Rephrased the map window title as natural Swedish.',
    1306: 'Added the Swedish article while preserving the .csv extension.',
    1307: 'Clarified that Tab means tab-separated format; preserved product name and extensions.',
    1308: 'Translated the importer name naturally; preserved product name and CSV acronym.',
    1309: 'Clarified that Tab means tab-separated format; preserved product name and extensions.',
    1310: 'Translated the importer name naturally; preserved product name and CSV acronym.',
    1311: 'Clarified that Tab means tab-separated format; preserved product name and extensions.',
    1312: 'Translated the importer name naturally; preserved product name and CSV acronym.',
    1313: 'Added the Swedish article while preserving the .ldif extension.',
    1314: 'Translated the descriptive name; kept the LDAP protocol acronym and file extension.',
    1315: 'Translated the importer title naturally; kept the LDIF format name.',
    1317: 'Translated the importer title naturally; kept the vCard standard name.',
    1319: 'Harmonized work-related contact labels with the reviewed phone labels.',
    1320: 'Harmonized home-related contact labels with the reviewed phone labels.',
    1322: 'Harmonized work-related contact labels with the reviewed phone labels.',
    1323: 'Harmonized home-related contact labels with the reviewed phone labels.',
    1341: 'Rephrased the warning naturally and preserved the established term “sammanträde”.',
    1344: 'Rephrased “deletion notice” as a clear message about the removed meeting.',
    1345: 'Rephrased the deletion notice naturally.',
    1346: 'Used an idiomatic Swedish demonstrative with the established calendar term.',
    1347: 'Rephrased the meeting-deletion message concisely.',
    1348: 'Corrected the wrong recipient: the source says other participants, not the organizer.',
    1351: 'Rephrased the organizer deletion notice naturally.',
    1352: 'Rephrased the titled-meeting prompt while preserving the {0} placeholder and quotes.',
    1353: 'Rephrased the task deletion warning naturally.',
    1354: 'Rephrased the organizer deletion notice naturally.',
    1355: 'Used an idiomatic Swedish demonstrative for the task.',
    1356: 'Rephrased the task-deletion message concisely.',
    1357: 'Used an idiomatic Swedish demonstrative for the memo.',
    1358: 'Rephrased the memo deletion warning naturally.',
    1359: 'Rephrased the organizer deletion notice naturally.',
}
for i in new_indices:
    row = {
        'msgid': po[i].msgid,
        'msgctxt': po[i].msgctxt or None,
        'po_index': i,
        'result': 'corrected' if (po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) else 'reviewed-no-change',
        'reviewed_date': '2026-12-05',
        'batch': 'batch-17',
    }
    if i in notes:
        row['review_note'] = notes[i]
    rows.append(row)
# Mark the consistency follow-up without counting it as a new corrected PO entry.
row1274=by_index[1274]
row1274['follow_up_batch']='batch-17'
row1274['review_note']=(row1274.get('review_note','')+' Harmonized label order with the approved Delstat/län term in batch 17.').strip()
rows.sort(key=lambda r:r['po_index'])
m['reviewed_keys']=rows;m['reviewed_count']=len(rows);m['remaining_count']=6388-len(rows)
corrected_new=sum((po[i].msgstr != original[i].msgstr or po[i].msgstr_plural != original[i].msgstr_plural) for i in new_indices)
unchanged=sum((po[i].msgstr == original[i].msgstr and po[i].msgstr_plural == original[i].msgstr_plural) for i in new_indices)
m.setdefault('batches',[]).append({'batch':'batch-17','range':'POT entries 1280–1359','rows_reviewed':len(new_indices),'corrected':corrected_new,'reviewed_no_change':unchanged,'already_reviewed_rows_skipped':[],'follow_up_harmonizations':[1274]})
manifest_path.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print(f'Added {len(new_indices)} reviewed rows; {corrected_new} newly corrected; {unchanged} unchanged; one prior label harmonized; {6388-len(rows)} remaining.')
