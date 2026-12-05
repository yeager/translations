import json
from pathlib import Path
import polib
p=Path(__file__).parent
po_path=p/'evolution.gnome-51.sv.reviewed.po';original_path=p/'evolution.gnome-51.sv.original.po';pot_path=p/'pot-before-batch-24-2026-12-05.pot';manifest_path=p/'row-review-progress.json'
po=polib.pofile(str(po_path));original=polib.pofile(str(original_path));pot=polib.pofile(str(pot_path));manifest=json.loads(manifest_path.read_text())
rows=manifest['reviewed_keys'];by_index={r['po_index']:r for r in rows};new_indices=[i for i in range(1924,2004) if i not in by_index]
if len(new_indices)!=80 or new_indices[0]!=1924 or new_indices[-1]!=2003:raise SystemExit(f'Unexpected selection: {new_indices[:3]}…{new_indices[-3:]} ({len(new_indices)})')
fixes={
1924:'%02i-minutersintervall',
1929:'Ange uppskattad tidsåtgång:',
1935:'Obligatoriska deltagare',
1938:'Ordförande',
1944:'Obligatorisk deltagare',
1947:'Åtgärd krävs',
1949:'Slutfört',
1951:'Ange lösenordet för att komma åt information om när deltagarna är lediga eller upptagna på servern %s som användaren %s',
1952:'Felorsak: %s',
1954:'Frånvarande',
1959:'Visa _utzoomat',
1960:'_Uppdatera deltagarnas tillgänglighet',
1964:'_Alla personer och resurser',
1965:'Alla _personer och en resurs',
1966:'_Obligatoriska deltagare',
1967:'Obligatoriska deltagare och _en resurs',
1976:'Visningsnamn',
1984:'Ej angiven',
1993:'Slutförandedatum',
1994:'Slutförd',
1998:'Uppskattad tidsåtgång',
}
notes={
1924:'The source comment explains that the number is the length of each time-grid interval; “minutersintervall” is idiomatic Swedish.',
1929:'The label introduces three numeric duration fields; “Ange uppskattad tidsåtgång:” is concise and grammatical with the following fields.',
1935:'Used the standard Swedish role term obligatorisk for attendees whose participation is required.',
1938:'Replaced the literal “ordförandepersoner” with the natural role name “ordförande”.',
1944:'Used the established attendee role term obligatorisk.',
1947:'Rephrased the attendee status as a concise Swedish status label.',
1949:'Translated the completion state with the established task term slutfört.',
1951:'Rephrased the awkward free/busy construction as the information users need and preserved both placeholders in order.',
1952:'Replaced the roundabout phrase “anledning till felet” with the standard compound felorsak; retained %s.',
1954:'Used the concise Swedish availability status “Frånvarande”.',
1959:'Corrected the adjective agreement in the zoom option and kept the accelerator on a non-Nordic letter.',
1960:'Rephrased the slash construction as the attendees’ availability; retained one accelerator.',
1964:'Replaced “allt folk” with the natural “alla personer”; kept the menu accelerator.',
1965:'Replaced “allt folk” with “alla personer” and retained the accelerator on personer.',
1966:'Translated required people as the established participant term and retained an accelerator.',
1967:'Used the established required-participant wording and kept the accelerator on “en”.',
1976:'“Common Name” is the attendee’s displayed name in this table; visningsnamn is the natural Swedish UI label.',
1984:'This is the zero/unspecified task-priority option; “Ej angiven” states that no priority has been set.',
1993:'Aligned the task table with the established term slutförandedatum used in validation messages.',
1994:'Corrected gender agreement for the task column and aligned it with task completion terminology.',
1998:'Used the established Swedish task term uppskattad tidsåtgång.',
}
for i,t in fixes.items():po[i].msgstr=t
po.save(str(po_path))
for i in new_indices:
 e=po[i];o=original[i];changed=e.msgstr!=o.msgstr or e.msgstr_plural!=o.msgstr_plural
 row={'msgid':pot[i].msgid,'msgctxt':pot[i].msgctxt or None,'po_index':i,'result':'corrected' if changed else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-24'}
 if i in notes:row['review_note']=notes[i]
 rows.append(row)
rows.sort(key=lambda r:r['po_index']);manifest['reviewed_keys']=rows;manifest['reviewed_count']=len(rows);manifest['remaining_count']=len(pot)-len(rows)
corrected=sum(po[i].msgstr!=original[i].msgstr or po[i].msgstr_plural!=original[i].msgstr_plural for i in new_indices)
manifest.setdefault('batches',[]).append({'batch':'batch-24','range':'POT entries 1924–2003','rows_reviewed':80,'corrected':corrected,'reviewed_no_change':80-corrected,'already_reviewed_rows_skipped':[]})
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Batch 24',len(new_indices),'rows;',corrected,'corrected;',80-corrected,'unchanged; progress',len(rows),'/',len(pot),'remaining',len(pot)-len(rows))
