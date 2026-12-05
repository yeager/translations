import json
from pathlib import Path
import polib
p=Path(__file__).parent
po_path=p/'evolution.gnome-51.sv.reviewed.po'; original_path=p/'evolution.gnome-51.sv.original.po'; pot_path=p/'pot-before-batch-23-2026-12-05.pot'; manifest_path=p/'row-review-progress.json'
po=polib.pofile(str(po_path));original=polib.pofile(str(original_path));pot=polib.pofile(str(pot_path));manifest=json.loads(manifest_path.read_text())
rows=manifest['reviewed_keys'];by_index={r['po_index']:r for r in rows}
new_indices=[i for i in range(1843,1924) if i not in by_index]
if len(new_indices)!=80 or new_indices[0]!=1843 or new_indices[-1]!=1923:raise SystemExit(f'Unexpected selection: {new_indices[:3]}…{new_indices[-3:]} ({len(new_indices)})')
fixes={
1843:'dagar',
1845:'Eget _påminnelseljud',
1850:'_Schema',
1851:'Hämta information om när deltagarna är lediga eller upptagna.',
1853:'Klicka här för att öppna webbadressen',
1854:'Klicka här för att öppna kartan',
1869:'Ej angiven',
1874:'Färdigställandegrad:',
1875:'Tids_zon:',
1878:'_Uppskattad tidsåtgång:',
1879:'Uppgiftens startdatum har redan passerat',
1880:'Uppgiftens förfallodatum har redan passerat',
1881:'Uppgiften kan inte redigeras eftersom den valda uppgiftslistan inte kunde öppnas',
1882:'Uppgiften kan inte redigeras eftersom den valda uppgiftslistan är skrivskyddad',
1883:'Ändringar i uppgiften skickas inte till deltagarna eftersom du inte är organisatör',
1884:'Förfallodatumet är ogiltigt',
1885:'Slutförandedatumet är ogiltigt',
1886:'Slutförandedatumet kan inte ligga i framtiden',
1887:'Förfallodatumet får inte vara samma datum som startdatumet',
1890:'Anger om uppgiften ska gälla hela dagen',
1921:'Spara aktuella ändringar och stäng redigeraren',
}
notes={
1843:'The source context is “every [y] [days]”; plural dagar is required after the numeric interval.',
1845:'“Eget påminnelseljud” is more idiomatic for a user-selected custom reminder sound; the mnemonic is on a plain Swedish letter.',
1850:'The page queries attendee availability; Schema names the schedule view, whereas Boka would mean booking an appointment.',
1851:'Replaced the unnatural “ledig-/upptageninformation” with a clear description of checking attendees’ availability.',
1853:'Replaced the abbreviation URL:en with the Swedish user-facing term webbadressen.',
1854:'Added the required definite article: the link opens the map shown for this event.',
1869:'The priority zero value means no priority has been specified; “Ej angiven” expresses that state naturally.',
1874:'Replaced the awkward “Procent klar” label with the standard Swedish term for percent complete.',
1875:'Corrected the Swedish compound to the single word tidszon; retained the mnemonic on z.',
1878:'Replaced the calque “beräknad tidslängd” with the natural task-duration term tidsåtgång; retained one accelerator.',
1879:'Corrected the type from time to date and clarified that the task start date has passed.',
1880:'Corrected the type from time to date and used the established task term förfallodatum.',
1881:'Changed markerad to vald for a selected task list and simplified the subordinate clause.',
1882:'Changed markerad to vald for a selected task list and made the statement more direct.',
1883:'Removed the unidiomatic “ändringar gjorda till” and corrected the clause structure.',
1884:'Removed the redundant phrase “inte ett giltigt datum”; the date field is simply invalid.',
1885:'Replaced the awkward “datumet för genomförande” with the Swedish compound slutförandedatum.',
1886:'Used the same slutförandedatum terminology and the idiomatic verb ligga for a date in the future.',
1887:'Clarified that the due date must not be the same date as the task start date.',
1890:'Replaced the awkward “Växlar huruvida” boilerplate with a direct setting description.',
1921:'Changed förändringar to the standard UI term ändringar and added the definite form redigeraren.',
}
for i,t in fixes.items():po[i].msgstr=t
po.save(str(po_path))
for i in new_indices:
 e=po[i];o=original[i];changed=e.msgstr!=o.msgstr or e.msgstr_plural!=o.msgstr_plural
 r={'msgid':pot[i].msgid,'msgctxt':pot[i].msgctxt or None,'po_index':i,'result':'corrected' if changed else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-23'}
 if i in notes:r['review_note']=notes[i]
 rows.append(r)
rows.sort(key=lambda r:r['po_index']);manifest['reviewed_keys']=rows;manifest['reviewed_count']=len(rows);manifest['remaining_count']=len(pot)-len(rows)
corrected=sum(po[i].msgstr!=original[i].msgstr or po[i].msgstr_plural!=original[i].msgstr_plural for i in new_indices)
manifest.setdefault('batches',[]).append({'batch':'batch-23','range':'POT entries 1843–1923, excluding previously reviewed entry 1863','rows_reviewed':80,'corrected':corrected,'reviewed_no_change':80-corrected,'already_reviewed_rows_skipped':[1863]})
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Batch 23',len(new_indices),'rows;',corrected,'corrected;',80-corrected,'unchanged; progress',len(rows),'/',len(pot),'remaining',len(pot)-len(rows))
